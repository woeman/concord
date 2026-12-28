# Lamashtu, whom Pazuzu drives away (clay and stone amulets, 900 to 500 BC): python lamashtu.py STAR      (KEEP=1 keeps the carved head and painted skin)
# One star: still held in cracked clay. Two: her snakes and her reed boat, as on the amulets. Three: her names behind her, broken amulets round her, a black river, and the seal that holds her.
import bpy,sys,os,time,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from rags import *;from skin import skin;from body import woman;from lioness import Lioness
from move import Mover
HERE=os.path.dirname(os.path.abspath(__file__));STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True);KEEP=int(os.environ.get('KEEP') or 0);QUICK=bool(os.environ.get('QUICK'));v3=lambda *a:np.array(a,float)
thin={1:1.,2:.55,3:.45}[STAR];fat={1:-.1,2:1.,3:1.15}[STAR]
P=Person(woman({1:.55,2:.25,3:.25}[STAR],thin,{1:.55,2:.8,3:.9}[STAR],(.8,.2,0),{'torso/measure-shoulder-dist-incr':.35,'neck/neck-scale-horiz-incr':.5,'neck/neck-scale-vert-decr':.55*(STAR>1),'arms/*-lowerarm-muscle-incr':.6,'arms/*-upperarm-shoulder-muscle-incr':.5}),head=1.,hand={1:1.46,2:1.42,3:1.52}[STAR],height=1.70,foot=1.2,thick={k:v*fat for k,v in {'arm_*_01':.012,'arm_*_02':.012,'arm_*_twist':.012,'arm_*_collar':.008,'neck_01':.012,'spine_03':.006,'spine_02':.004}.items()});J=P.J
F_=np.array(tris([[c[0] for c in q] for q in P.F['body']]));ix=lambda *k:[i for i,b in enumerate(P.B) if b.startswith(k)];_h=P.W[:,ix('fist','index','thumb','head','jaw')].sum(1);V=P.V+(P.V-eased(P.V,F_,14))*({1:1.7,2:1.,3:1.2}[STAR]*(1-.7*np.clip(_h*1.3,0,1)))[:,None];P.V=V
SK={1:G_(160,108,64),2:G_(164,109,60),3:G_(166,108,58)}[STAR];ROBE={1:G_(108,82,60),2:G_(126,102,82),3:G_(112,94,82)}[STAR];FUR={1:G_(170,122,72),2:G_(178,120,62),3:G_(188,122,58)}[STAR];CLAY=G_(150,104,66)
M0=Mover(P);HR,HL=M0.hand['R'],M0.hand['L'];NKJ=J['neck_01'];HD=J['head']+v3(0,.062,-.012);TOPK=J['spine_01'][1]+.055;HEM={1:.30,2:.10,3:.055}[STAR]
FG=Figure(f'l{STAR}',P.B,P.J);SM=Smith(FG,P.B,1.4);R=Rags(FG,SM,P,V,F_,P.W,('hair','grain'))
def woven(r,g):      # heavy wool, worn smooth, with small creases in it
    n=512;y,x=np.mgrid[:n,:n];w=np.sin(x*np.pi/3.2)*np.where((y//3.2)%2<1,1,-1);cr=g((26,5))+.6*g((9,3));return (.92+.028*g(30)+.025*g(5)+.05*w+.018*cr)[...,None]*np.array([1,.985,.965]),1.3*w+1.0*cr+.4*g(3)
tile(FG.tag+'-mud',FG.tex,woven,512,384,.88,.30,two=1);FG.tex['mud']=FG.tex.pop(FG.tag+'-mud')
def ripple(name,deep,line,n=384):      # dark water with its light painted in: the courts' lamps would turn it to brass
    r=np.random.default_rng(12);g=lambda s_:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(n,n)),s_,mode='wrap'));y,x=np.mgrid[:n,:n]/n;q=y*9+.30*g((16,60))+.12*g((8,30));l=np.exp(-((q%1-.5)/.075)**2)*smooth(g((10,44)),-.5,1.1)+.45*np.exp(-(((q*2.3)%1-.5)/.06)**2)*smooth(g((7,36)),.3,1.5);l=np.clip(l,0,1)[...,None];save(np.clip(G_(*deep)*(1+.18*g((5,22)))[...,None]*(1-l)+G_(*line)*l,0,1),f'{FG.tag}-{name}-c.png');FG.tex[name]=dict(c=f'{FG.tag}-{name}-c.png',unlit=1,rough=1,metal=0,size=n,q=84)
R.joints(TOPK,HEM if STAR>1 else .52,{1:8,2:8,3:6}[STAR])
for S,m in (('L',1),('R',-1)):
    if STAR>1:
        a=J[f'arm_{S}_02']*.65+J[f'arm_{S}_03']*.35;P.add(f'sleeve_{S}_1',f'arm_{S}_02',a+v3(0,-.05,0));P.add(f'sleeve_{S}_2',f'sleeve_{S}_1',a+v3(0,-.27,0))
bk=NKJ[2]-.13;P.add('veil_1','spine_03',v3(0,NKJ[1]-.06,bk));P.add('veil_2','veil_1',v3(0,NKJ[1]-.34,bk-.03))
for f in {1:('lamashtu_1.py',),2:('lamashtu_2.py',),3:('lamashtu_3.py',)}[STAR]:PART='joints';exec(open(os.path.join(HERE,f)).read())
P.W=np.c_[P.W,np.zeros((len(P.W),len(P.B)-P.W.shape[1]))];R.W=P.W
W1=lambda n:FG.bone(n,1)[0];pick=lambda n,k:np.repeat(W1(n)[None],k,0);BODYT=bvh(V,F_)
# ------------------------------------------------------------------ her head: a lioness, on a woman's neck
CH=v3(0,NKJ[1]-.035,NKJ[2]+.045);LH=Lioness(HD,{1:1.02,2:1.10,3:1.16}[STAR],.80,([HD+v3(0,-.03,-.01),NKJ+v3(0,.03,.004),NKJ+v3(0,-.05,.006),NKJ+v3(0,-.17,.020)],[.078,.063,.070,.040]));_c=f'/tmp/lam-head{STAR}.pkl'
if KEEP and os.path.exists(_c):LH.H,LH.Jw=pickle.load(open(_c,'rb'))
else:LH.carve(faces=(11000,1800));pickle.dump((LH.H,LH.Jw),open(_c,'wb'))
now('head carved')
def headw(X):t=smooth(X[:,1],HD[1]-.13,HD[1]-.05)[:,None];u=smooth(X[:,1],NKJ[1]-.03,NKJ[1]+.03)[:,None];return W1('head')*t+(W1('neck_01')*u+W1('spine_03')*(1-u))*(1-t)
LH.place(FG,'lion',headw,FUR,size=640 if STAR==1 else 768,bumps=640,skin=(SK*.92,((HD[1]-NKJ[1]+.02)/LH.k,(HD[1]-NKJ[1]+.12)/LH.k)),light=lambda q:(1+.14*smooth(q[:,2],.0,.12)*smooth(q[:,1],-.16,-.08))[:,None]*np.ones(3));now('head painted')
# ------------------------------------------------------------------ her skin
arm=R.arm;hid=((V[:,1]>NKJ[1]-.01)&(arm<.3))|((V[:,1]<NKJ[1]-.20)&(arm<.25)) if STAR==1 else ((arm<.35)&((V[:,1]<NKJ[1]-.22)|(V[:,1]>NKJ[1]-.045))&(V[:,1]>.16))|(P.W[:,ix('arm_L_01','arm_R_01','arm_L_collar','arm_R_collar')].sum(1)>.7)
if STAR==1:hid&=arm<.3
hid|=(arm<.12)&(V[:,1]<NKJ[1]-.05)&(np.abs(V[:,0])>np.maximum(V[:,1]-NKJ[1]+.20,0)*.56+.045)
_c=f'/tmp/lam-skin{STAR}.pkl'
if KEEP and os.path.exists(_c):a,b=pickle.load(open(_c,'rb'));[FG.p.setdefault(k,[]).extend([(*q[:4],np.c_[q[4],np.zeros((len(q[4]),max(0,len(P.B)-q[4].shape[1])))],q[5]) for q in l]) for k,l in a.items()];FG.tex.update(b)
else:t0=dict(FG.tex);p0=set(FG.p);skin(P,FG,FG.tag,dict(skin=SK,hair=SK*.7,age={1:1.,2:.5,3:.5}[STAR],dust={1:.45,2:.05,3:.05}[STAR],dusty=CLAY,beast=1),hide=hid,sizes=(512,2048),out=(256,768),seed=STAR);pickle.dump(({k:v for k,v in FG.p.items() if k not in p0},{k:v for k,v in FG.tex.items() if k not in t0}),open(_c,'wb'))
for S,q in (('L','l'),('R','r')):      # claws
    for f in range(1,6):
        a,b=P.jn(f'{q}-finger-{f}-3'),P.jn(f'{q}-finger-{f}-4');d=n_(b-a);p=M0.hand[S]['p'];B={1:'thumb',2:'index'}.get(f,'fist')+f'_{S}_3';C=bez([b-d*.016,b+d*.012-p*.003,b+d*.030+p*.010,b+d*.036+p*.026],7);X,F,U,N=tube(C,np.array([.0085,.0088,.0080,.0066,.0048,.0028,.0004])*(1.15 if STAR==3 else 1.),7,flat=.8);FG.put('silk|grain',X,F,U*.3,B,G_(58,40,32),N)
now('skin')
# ------------------------------------------------------------------ the robe: skirt, two crossed panels, sash, wide sleeves
R.skirt(ROBE,rag={1:.20,2:.055,3:.07}[STAR],seed=20+STAR,folds={1:15,2:15,3:16}[STAR],slim={1:.9,2:.95,3:1.0}[STAR],flare={1:.03,2:.055,3:.085}[STAR],nU=150,nV={1:16,2:26,3:26}[STAR],over=.5)
nzf=Noise(6);fold=lambda p,k,s_:np.sin((p@n_(np.array(k,float)))*s_*6.283+1.3*nzf(p,5.))*.5+.5;yv=NKJ[1]-{1:.215,2:.235,3:.215}[STAR]      # where the neck of the robe closes
Q=V.copy();E_=eased(V,F_,70,.6);N_=normals(E_,F_)      # cloth goes straight from one high place to the next: the body eased, and pushed out until it covers her
_ch=smooth(V[:,1],TOPK-.02,TOPK+.06)*smooth(-V[:,1],-NKJ[1]+.02,-NKJ[1]+.10)*(1-smooth(arm,.2,.6));Q=V+(E_-V)*_ch[:,None];_i=np.where((_ch>0)&(arm<.8))[0];_o=np.zeros(len(V))
from scipy.spatial.distance import cdist
def even(v,r):g=np.exp(-(cdist(E_[_i],E_[_i][::2])/r)**2);dn=np.maximum((cdist(E_[_i][::2],E_[_i][::2])<.012).sum(1),1.);g=g/dn;o=np.zeros((len(V),)+v.shape[1:]);o[_i]=(g@v[_i][::2])/g.sum(1).reshape((-1,)+(1,)*(v.ndim-1));return o      # smoothed by distance, not by corner, so a tight ring of corners leaves no mark
_S=even(V,.050);_n=n_(even(N_,.050)+1e-9);_o=even(np.maximum(((V-_S)*_n).sum(1),0),.060);_c=(_ch*(arm<.8))[:,None];Q=V+(_S+_n*(_o*1.25+.006)[:,None]-V)*_c
BB=Surface(Q,F_,P.W).part((V[:,1]>TOPK-.17)&(V[:,1]<NKJ[1]+.03)&(arm<{1:.62,2:.80,3:.80}[STAR])).finer(1,.4);x,y,z=BB.V.T;sh=J['arm_L_01'][0];cut_=np.minimum((sh+(.085 if STAR>1 else -.004))-np.abs(x)-.35*np.maximum(NKJ[1]-.12-y,0)*(STAR==1),NKJ[1]+.012-y+.10*np.abs(x))
for sg,o in ((-1,.016),(1,.038)):      # the panel over her left breast lies on top
    line=(x*sg)+.012+(yv-y)*.56;front=smooth(z,-.03,.01);f=np.minimum(cut_,np.where(front>.02,line*.87+(1-front)*.3,.3) if sg>0 else np.where(front>.02,line*.87+(1-front)*.3,-.05));f=np.minimum(f,y-TOPK+.040);K=BB.cut(f);p=K.V;g=fold(p,(sg*.87,-.44,.1),13.)**1.4;el=(p[:,0]*sg+.012+(yv-p[:,1])*.56)*.87;col_=smooth(-el,-.034,-.026)*smooth(p[:,2],.0,.03);w=K.W.copy()
    SM.shell(K,'silk|mud',ROBE*((.60+.50*g)*(1-col_)+1.10*col_)[:,None]*(1. if sg>0 else .90),o+(.012 if sg>0 else .004)*g*(1-col_)*smooth(p[:,1],TOPK-.04,TOPK+.10)+.012*col_+.0015*nzf(p,14.),.012,4.5,rim=.0070,rimtone=ROBE*.86)
def band(y0,y1,t,tone,n,seed,lift=.012,W=None):      # the sash: one broad cloth wound round and round
    A=np.linspace(0,2*np.pi,73);r=np.random.default_rng(seed);k=n*5+1;v=np.linspace(0,1,k);r0=np.array([nd.gaussian_filter1d(R.girth(y0+(y1-y0)*q,A[:-1]),2.,mode='wrap') for q in np.linspace(0,1,5)]);r0=np.array([np.interp(v,np.linspace(0,1,5),r0[:,j]) for j in range(72)]).T;r0=np.maximum(r0,r0.mean(0)*.985);r0=np.c_[r0,r0[:,:1]];ph=r.uniform(0,6.28,3);sl=.010*np.sin(A+ph[0])+.006*np.sin(2*A+ph[1]);w_=n*v[:,None]+.25*np.sin(A*2+ph[2])[None]*np.sin(np.pi*v)[:,None];bul=np.abs(np.sin(np.pi*w_))**.6
    rr=r0+lift+t*bul*np.sin(np.pi*np.clip(v*1.0+.0,.02,.98))[:,None]**.35;X=np.stack([np.sin(A)[None]*rr,y0+(y1-y0)*v[:,None]+sl[None],np.cos(A)[None]*rr-.005],-1).reshape(-1,3);m=73;F=np.array([q for i in range(k-1) for j in range(72) for q in ((i*m+j,i*m+j+1,i*m+m+j),(i*m+j+1,i*m+m+j+1,i*m+m+j))]);N=normals(X,F);N=N.reshape(k,m,3);N[:,0]=N[:,-1]=n_(N[:,0]+N[:,-1]);N=N.reshape(-1,3);FG.put('silk|mud',X,F,np.c_[np.tile(A,k)*.8,np.repeat(v,m)*.8],pick('hips',len(X))*.45+pick('spine_01',len(X))*.55,tone*(.55+.55*bul.reshape(-1,1)),N)
band(TOPK-.050,TOPK+{1:.050,2:.085,3:.095}[STAR],.015,ROBE*{1:1.05,2:1.16,3:1.18}[STAR],{1:3,2:4,3:4}[STAR],4,.044)
def sleeve(S,m,drop,seed):
    a,b,c=[J[f'arm_{S}_0{i}'] for i in (1,2,3)];st=a+(a-b)*.14+v3(-m*.01,.004,0);en=b+(c-b)*.52;t=np.linspace(0,1,24);C=curve([st,a*.4+b*.6,b,en],24);T=n_(np.gradient(C,axis=0));nU=44;A=np.linspace(0,2*np.pi,nU+1);r=np.random.default_rng(seed);ph=r.uniform(0,6.28,4);X=[];W=[];q1,q2=[J[f'sleeve_{S}_{i}'] for i in (1,2)]
    for i,u in enumerate(t):
        up=n_(v3(0,1,0)-T[i]*T[i][1]);sd=np.cross(T[i],up);tr=BODYT;h=[tr.ray_cast(tuple(C[i]+o*.25),tuple(-o),.25)[3] for o in (up,-up,sd,-sd)];rr=max([.25-q for q in h if q is not None and q<.25]+[.035]);rr=min(rr,.105)+.004+.022*u;D=drop*smooth(u,.10,1.)**1.5;ca,sa=np.cos(A),np.sin(A);lo=np.maximum(-ca,0);fo=np.sin(A*7+ph[0]+u*1.5)*.5+np.sin(A*11+ph[1])*.3
        P_=C[i]+up*(ca*rr)[:,None]+sd*(sa*(rr*(1+.25*u)+.010*fo*smooth(lo,0,.4)*u))[:,None]+v3(0,-1,0)*(lo**1.25*D*(1+.05*np.sin(A*5+ph[2])))[:,None]+T[i]*(.05*u*lo)[:,None]*1.;X.append(P_);h_=smooth(-(P_[:,1]-C[i][1]),.05,.16);k=smooth(-(P_[:,1]-q2[1]),-.07,.09);e=smooth(np.array([u]),.45,.62)[0];w=pick(f'arm_{S}_01',nU+1)*(1-e)+pick(f'arm_{S}_02',nU+1)*e;cl=smooth(np.array([u]),0,.12)[0];w=w*(.35+.65*cl)+pick(f'arm_{S}_collar',nU+1)*(.65-.65*cl);W.append(w*(1-h_)[:,None]+(pick(f'sleeve_{S}_1',nU+1)*(1-k)[:,None]+pick(f'sleeve_{S}_2',nU+1)*k[:,None])*h_[:,None])
    X=np.array(X);G=X.copy();X=X.reshape(-1,3);W=np.vstack(W);k=nU+1;F=np.array([q for i in range(23) for j in range(nU) for q in ((i*k+j,i*k+j+1,i*k+k+j),(i*k+j+1,i*k+k+j+1,i*k+k+j))]);N=normals(X,F)
    if (N*(X-np.repeat(C,k,0))).sum()<0:F=F[:,::-1];N=-N
    N=N.reshape(24,k,3);N[:,0]=N[:,-1]=n_(N[:,0]+N[:,-1]);N=N.reshape(-1,3);f=np.sin(np.tile(A,24)*7+ph[0]+np.repeat(t,k)*1.5)*.5+.5;col=ROBE*(.70+.36*f)[:,None]*(1-.22*smooth(np.repeat(t,k),.7,1.)*smooth(-np.cos(np.tile(A,24)),0,1))[:,None];FG.put('silk|mud',X,F,np.c_[np.tile(A,24)*.55,np.repeat(t,k)*2.6],W,col,N);SM.bead(G[-1],.0075,'silk|mud',ROBE*.60,W[-k:],5,True,step=.02)
if STAR>1:
    for S,m in (('L',1),('R',-1)):sleeve(S,m,{2:.46,3:.52}[STAR],7+m)
now('robe')
# ------------------------------------------------------------------ the cloth over her head, dropped on her by the simulation so that it falls as cloth does
def veil(seed=1,w={1:.33,2:.50,3:.52}[STAR],L={1:.80,2:1.0,3:1.05}[STAR]):
    k=LH.k;sk,sf=boss(1.,260,1.);sk=sk*np.array([.122*LH.wide+.004,.128,.150])*k+LH.w([0,.020,-.012]);nx,nz_=61,58;zf=LH.w([0,.13,.028])[2];yt=sk[:,1].max()+.012;X=np.array([[x_,yt+.02*np.cos(x_*5),zf-L*v] for v in np.linspace(0,1,nz_) for x_ in np.linspace(-w,w,nx)]);F=np.array([q for i in range(nz_-1) for j in range(nx-1) for q in ((i*nx+j,i*nx+j+1,i*nx+nx+j),(i*nx+j+1,i*nx+nx+j+1,i*nx+nx+j))]);pin=np.exp(-(X[:,0]/.05)**2)*np.exp(-((X[:,2]-zf)/.03)**2);pin[pin<.2]=0
    parts=[(q[0],q[1]) for kk,l in FG.p.items() if kk=='silk|mud' for q in l if q[0][:,1].max()>TOPK+.12];hn=HD+v3(0,-.07,0);nk,nf=boss(1.,120,1.);nk=nk*[.078,.10,.078]+NKJ+v3(0,.02,0)
    X=drape(X,F,pin,[(sk,sf),(nk,nf),(V,R.TR),*parts],frames=46,thick=.011,stiff=8.);return X,F,nx,nz_
_c=f'/tmp/lam-veil{STAR}.pkl'
if KEEP and os.path.exists(_c):X,F,nx,nz_=pickle.load(open(_c,'rb'))
else:X,F,nx,nz_=veil();pickle.dump((X,F,nx,nz_),open(_c,'wb'))
N=normals(X,F);c=X.mean(0)
if N[nx*4+nx//2][1]<0:F=F[:,::-1];N=-N
def veilw(X):
    y=X[:,1];t=smooth(y,HD[1]-.10,HD[1]+.01)[:,None];dn=smooth(-(y-(NKJ[1]-.10)),-.05,.10)*smooth(-X[:,2],-NKJ[2]-.02,-NKJ[2]+.08);k=smooth(-(y-J['veil_2'][1]),-.10,.10);dn,k=dn[:,None],k[:,None];lo=W1('spine_03')*(1-dn)+(W1('veil_1')*(1-k)+W1('veil_2')*k)*dn;return W1('head')*t+lo*(1-t)
G=X.reshape(nz_,nx,3);hol=nd.gaussian_filter(((X-eased(X,F,10))*N).sum(1).reshape(nz_,nx),1.).ravel();tone=ROBE*np.clip(.95+22*hol,.55,1.35)[:,None];FG.put('silk|mud',X,F,np.stack(np.meshgrid(np.linspace(0,3.2,nx),np.linspace(0,3.4,nz_)),-1).reshape(-1,2),veilw(X),tone,N)
edge=np.vstack([G[0],G[1:,-1],G[-1,::-1][1:],G[::-1,0][1:-1]]);SM.bead(edge,.0072,'silk|mud',ROBE*.62,veilw(edge),5,True,step=.018);now('veil')
for f in {1:('lamashtu_1.py',),2:('lamashtu_2.py',),3:('lamashtu_3.py',)}[STAR]:PART='build';exec(open(os.path.join(HERE,f)).read())
if not QUICK:settle(FG,skip=('silk|iris','hide|trunk','silk|glow'))
FG.out();json.dump(dict(up=P.UP,order=P.B,hands={k:{a:list(map(float,b)) for a,b in v.items()} for k,v in M0.hand.items()}),open(FG.tag+'-bones.json','w'));now('done')
