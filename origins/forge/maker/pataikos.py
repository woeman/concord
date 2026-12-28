# The Pataikos, the squat carved figure Phoenician crews set on the prow (Phoenicia): python pataikos.py STAR      (KEEP=1 keeps the carving, KEEP=2 its painting too)
import bpy,sys,os,time,pickle;HERE=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[HERE]
from person import *;from clay import *;from gear import *
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True);KEEP=int(os.environ.get('KEEP') or 0)
FACE={'nose/nose-scale-horiz-incr':.7,'nose/nose-width1-incr':.5,'nose/nose-flaring-incr':.5,'nose/nose-volume-incr':.5,'eyebrows/eyebrows-trans-forward':.8,'eyebrows/eyebrows-angle-down':.5,'cheek/*-cheek-bones-incr':.8,'cheek/*-cheek-volume-incr':.5,'chin/chin-width-incr':.5,'head/head-square':.4}
BODY={'neck/neck-scale-horiz-incr':1.,'neck/neck-scale-depth-incr':.8,'torso/torso-muscle-dorsi-incr':.3,'torso/torso-muscle-pectoral-incr':.35,'stomach/stomach-pregnant-incr':.55,'torso/torso-scale-depth-incr':.7,'torso/torso-scale-horiz-incr':.6,'arms/*-upperarm-shoulder-muscle-incr':1.,'arms/*-upperarm-muscle-incr':1.,'arms/*-lowerarm-muscle-incr':1.,'legs/*-lowerleg-muscle-incr':.8,'legs/*-upperleg-muscle-incr':.8,'stomach/stomach-tone-decr':.8}
P=Person(man(.35,.90,(.75,.25,0),FACE,BODY),head={1:2.04,2:2.04,3:2.10}[STAR],hand=1.42,foot=1.22,thick={'arm_*_01':.020,'arm_*_02':.026,'arm_*_twist':.026,'arm_*_collar':.012,'leg_*_01':.020,'leg_*_02':.030,'leg_*_03':.012,'spine_03':.012,'spine_02':.016,'spine_01':.016,'neck_01':.016});J=P.J
# a man cut short: half his legs taken away and his trunk made broad, as the carvers made him
LEG,FL=.49,.13;HIP=J['hips'][1];NK_=J['neck_01'][1]
def squat(p):
    p=np.array(p,float);y=p[...,1].copy();b=smooth(y,.55,.80)*(1-smooth(y,NK_-.02,NK_+.10));p[...,1]=np.where(y<FL,y,np.where(y<HIP,FL+(y-FL)*LEG,y-(HIP-FL)*(1-LEG)));p[...,0]*=1+.13*b+.10*smooth(-y,-.75,-.2)*(1-b);p[...,2]*=1+.10*b;return p
JH0=J['head'].copy();G0=np.array([0,P.g,0]);P.V=squat(P.V)
for k in list(J):J[k]=squat(J[k])
DECK=np.array([0,1.02,.20]) if STAR==3 else np.zeros(3);P.V=P.V+DECK      # at three stars he stands on the bows of a ship
for k in J:J[k]=J[k]+DECK*(k!='root')
MF=np.array(tris([[c[0] for c in q] for q in P.F['body']]));S=P.S;V0=P.V;R=P.head;ex,ey,ez=(lambda E:(E.max(0)+E.min(0))/2)(S[np.unique([c[0] for q in P.F['helper-l-eye'] for c in q])])
hd=lambda p:squat((np.asarray(p,float)-G0-JH0)*R+JH0)+DECK;back=lambda q:((q-J['head'])/R+P0_)          # a place on MakeHuman's still head to the figure's space, and back again
P0_=(lambda h:np.array([0,h,0]))(0.);_a=hd([[0.,.8,0.]])[0];P0_=np.array([0,.8,0])-(_a-J['head'])/R
WOOD=G_(86,55,33);RED,BLUE,GESSO=G_(134,42,30),G_(50,74,98),G_(166,146,116)
# ------------------------------------------------------------------ locks of hair: strings of balls that melt into one another
class Locks:
    def __init__(s,L):s.q=np.vstack([a for a,r in L]);s.r=np.concatenate([np.broadcast_to(r,len(a)) for a,r in L]);s.i=np.repeat(np.arange(len(L)),[len(a) for a,r in L]);s.t=cKDTree(s.q);s.n=np.concatenate([np.arange(len(a)) for a,r in L])
    def __call__(s,p):d,i=s.t.query(p,k=6,workers=-1);return (d-s.r[i]).min(1)
    def seam(s,p):      # distance to the groove between one lock and the next, and how far across its lock a place is
        d,i=s.t.query(p,k=64,workers=-1);e=d-s.r[i];b=e.argmin(1);m=e.min(1);j=i[np.arange(len(p)),b][:,None];o=np.where((s.i[i]==s.i[j])&(np.abs(s.n[i]-s.n[j])<11),9.,e).min(1);return (np.minimum(o,.05)-m)*.5,s.i[i][np.arange(len(p)),b],m
def lock(pts,r0,r1,curl=0,side=1,n=34,wave=.0,ph=0.):      # curl: radius of the ringlet it ends in
    C=curve(pts,n);t=np.linspace(0,1,n);T=n_(np.gradient(C,axis=0));sd=n_(np.cross(T,[0,0,1.])+1e-6);C=C+sd*(wave*np.sin(t*9+ph)*t)[:,None];r=r0+(r1-r0)*t
    if curl:
        a=np.linspace(0,1.6*np.pi,22);q=curl*(1-.62*a/a[-1]);e=T[-1];s_=sd[-1]*side;c=C[-1]+s_*curl;C=np.vstack([C,c-s_*(np.cos(a)*q)[:,None]+e*(np.sin(a)*q)[:,None]+np.array([0,0,1.])*(.35*curl*a/a[-1])[:,None]]);r=np.r_[r,np.linspace(r1,r1*.85,22)]
    return C,r
def beardmass(s):      # the block the beard is cut from: full, as wide as the face, rounded off under the chin
    q=np.c_[np.abs(s[:,0]),s[:,1:]];d=join(ell(q,[0,.716,.082],[.090,.066,.074]),ell(q,[0,.668,.098],[.070,.056,.060]),.020);return join(d,path(q,[[.076,ey-.012,.050],[.082,.770,.050],[.078,.725,.060]],[.014,.022,.028]),.016)
def onmass(C,up):
    for _ in range(5):n=facing(beardmass,C,.002);C=C-n*(beardmass(C)-up)[:,None]*.9
    return C,n
def tress(a,y0,y1,r0,r1,up,curl,ph,way=0.):      # one lock laid on that block, waving down it and rolled up at its end
    t=np.linspace(0,1,30);side=1 if a>=0 else -1;an=a*(1-.10*t)+.075*np.sin(t*7.5+ph)*(.35+t)+way*side*np.sin(np.pi*t);C=np.c_[.088*np.sin(an),y0+(y1-y0)*t,.075+.085*np.cos(an)];C,n=onmass(C,up);r=r0+(r1-r0)*t
    if curl:T=n_(C[-1]-C[-3]);nn=n[-1];sd=n_(np.cross(T,nn))*side*(-1);b=np.linspace(0,2.9*np.pi,40);q=curl*(1-.80*b/b[-1]);c=C[-1]+sd*curl;K=c-sd*(np.cos(b)*q)[:,None]+T*(np.sin(b)*q)[:,None];K,_=onmass(K,up+.0045*b/b[-1]);C=np.vstack([C,K[1:]]);r=np.r_[r,np.linspace(r1,r1*.80,39)]
    return C,r
B_=[];ytop=lambda a:.716+.082*(1-np.cos(np.clip(abs(a),0,1.5)))**.9;ybot=lambda a:.624+.060*(1-np.cos(np.clip(a*.95,-1.5,1.5)))
for i in range(17):a=(i-8)/8*1.52;B_.append(tress(a,ytop(a),ybot(a)+.010*(i%2),.0092,.0072,.0010,.0125,i*1.9))
for i in range(12):a=(i-5.5)/5.5*1.34;B_.append(tress(a,ytop(a)+.004,.5*ytop(a)+.5*ybot(a)+.004*(i%2),.0086,.0066,.0065,.0115,i*2.3+1))
for m in (1,-1):      # the moustache, combed out from under the nose and rolled up over the beard
    for k in range(5):B_.append(lock([[m*.003,.7725+k*.0012-.004*(k>2),.1610-.0010*k],[m*.026,.7790-k*.0028,.1570],[m*(.053+.001*k),.7785-k*.0050,.1430],[m*(.074+.0015*k),.752-k*.0085,.124]],.0044,.0046,.0090 if k%2==0 else 0,m,wave=.0012,ph=k))
H_=[]
for i in range(17):      # combed back from the brow, over the crown and down on the shoulders
    u=(i-8)/8;a=u*1.27;t=np.linspace(.60+.95*abs(u)**3,3.62,9);rx=.094*np.sin(a);k=np.sqrt(max(.05,1-np.sin(a)**2*.93));C=np.c_[rx*(1+.05*np.sin(t*2)),ey+.026+.084*k*np.sin(t),.032+.122*k*np.cos(t)];e=C[-1];C=np.vstack([C,e+[rx*.10,-.035,-.004],e+[rx*.18,-.066-.018*(i%2),-.010]]);c,r_=lock(C,.0138,.0108,.0120,1 if u>=0 else -1,64,.0030,i*2.1);r_=r_*np.r_[np.linspace(.35,1,12),np.ones(len(r_)-12)];H_.append((c,r_))
BEARD=Locks(B_);HAIR=Locks(H_)
def rbox(p,c,h,r,A=None):q=p-np.asarray(c);q=q if A is None else q@A;q=np.abs(q)-(np.asarray(h)-r);return np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(q.max(1),0)-r
SM_=lambda x:.7415+10.5*x*x      # the line of the grin
MW=.0560
def features(d,s):      # s: in MakeHuman's own head space; distances come back in it too
    q=s.copy();q[:,0]=np.abs(q[:,0]);x=q[:,0]
    for c,r_,k in (([.050,.789,.131],[.026,.021,.025],.018),([0,.8010,.1660],[.0110,.0240,.0150],.009),([0,.7885,.1730],[.0165,.0145,.0180],.009),([.0170,.7865,.1610],[.0100,.0095,.0120],.006),([0,.7300,.145],[.028,.011,.018],.008)):d=join(d,ell(q,c,r_),k)
    d=join(d,path(q,[[.030,SM_(.03)+.040,.156],[.050,SM_(.045)+.020,.146],[.060,SM_(.050)+.002,.132]],[.0048,.0062,.0050]),.006)      # the fold a grin pushes up
    y=q[:,1]-SM_(x);op=np.sqrt(np.clip(1-(x/MW)**2,0,1))*.0152;g=np.maximum(np.abs(y)-op,.128-q[:,2]);d=join(d,np.maximum(np.maximum(np.abs(y)-op-.0052,x-MW-.003),np.abs(q[:,2]-(.1520-6.5*x*x))-.0068),.004);d=cut(d,g,.0022)
    tz=.1520-7.5*x*x
    for r_,(yc,hh) in enumerate(((.0058,.0062),(-.0062,.0052))):
        w=.0102 if r_==0 else .0092;i=np.clip(np.floor(x/w),0,5);cx=(i+.5)*w;a=np.stack([x-cx,q[:,1]-SM_(cx)-yc,q[:,2]-tz+.004],1);d=np.minimum(d,rbox(a,[0,0,0],[w*.47,hh,.0065],.0018))
    d=np.minimum(d,np.maximum(np.maximum(np.abs(y)-op-.002,x-MW),np.abs(q[:,2]-tz+.0115)-.0042))      # what the teeth stand in
    # eyes: a plain ball between two heavy lids, under a brow that comes down hard
    E=np.array([ex,ey,ez]);d=cut(d,ell(q,E+[0,-.001,.030],[.0215,.0086,.022]),.003);d=join(d,ell(q,E+[0,0,.0005],[.0185,.0160,.0155]),.0012)
    d=join(d,path(q,[E+[-.0175,-.0045,.0110],E+[-.006,.0044,.0190],E+[.007,.0072,.0175],E+[.0215,.0015,.0045]],[.0032,.0046,.0050,.0032]),.0018);d=join(d,path(q,[E+[-.0165,-.005,.0105],E+[-.004,-.0092,.0148],E+[.009,-.0080,.0122],E+[.0195,-.0010,.0045]],[.0028,.0042,.0042,.0028]),.0018)
    d=join(d,path(q,[[.0090,ey+.0105,.1625],[.022,ey+.0205,.1595],[.041,ey+.0325,.1455],[.061,ey+.0280,.116]],[.0090,.0110,.0100,.0060]),.004)
    for k,yy in enumerate((.040,.052)):d=d+.0026*np.exp(-((s[:,1]-ey-yy-.10*x-.0016*np.sin(s[:,0]*90+k))/.0022)**2)*(x<.05)*(s[:,2]>.08)
    for k in range(3):d=d+.0020*np.exp(-(((q[:,0]-ex-.021)*(.35-.35*k)+(q[:,1]-ey-.001+.003*k))/.0014)**2)*smooth(q[:,0],ex+.022,ex+.027)*smooth(-q[:,0],-ex-.040,-ex-.032)*(s[:,2]>.05)
    d=d+.0040*np.exp(-((x-.0050-.10*(q[:,1]-ey-.02))/.0018)**2)*np.exp(-((q[:,1]-ey-.021)/.011)**2)*(s[:,2]>.1)
    e=np.array([.0880,ey-.012,.024]);d=join(d,ell(q,e,[.0085,.0240,.0155]),.004);return cut(d,ell(q,e+[.0065,.002,.003],[.0060,.0150,.0085]),.003)
_m=np.unique(MF);_m=_m[(P.W[_m][:,[i for i,b in enumerate(P.B) if b.startswith(('arm','fist','index','thumb'))]].sum(1)<.2)&(np.abs(V0[_m,1]-J['hips'][1]-.20)<.04)]
BC,BR_=BELLY=(lambda w,a,b:(np.array([0,J['hips'][1]+.195,(a+b)/2+.052]),np.array([w*1.10,.185,(b-a)/2*1.12])))(np.abs(V0[_m,0]).max(),V0[_m,2].min(),V0[_m,2].max());print('belly',*BELLY)
def carved():
    hand=P.W[:,[i for i,b in enumerate(P.B) if b.startswith(('fist','index','thumb'))]].sum(1);head=P.W[:,[P.B.index('head'),P.B.index('jaw')]].sum(1);V=sharper(V0,MF,14,.22*(1-.85*np.clip(hand*1.5,0,1))*(1-1.*head));drop=np.zeros(len(V),bool)
    for m in (1,-1):drop|=np.linalg.norm(S-[m*ex,ey,ez],axis=1)<.0185
    drop|=(np.abs(S[:,0])>.066)&(S[:,1]>.735)&(S[:,1]<.872)&(S[:,2]>-.03)&(S[:,2]<.082)|(np.linalg.norm(np.abs(S)-[.008,.772,.148],axis=1)<.009)|(np.linalg.norm((S-[0,.7475,.14])*[.45,1.3,.6],axis=1)<.0145)
    t=bvh(V,MF);N=normals(V,MF)
    for i in np.unique(MF):
        if S[i][1]>.70 and S[i][2]>.03 and not drop[i]:h=t.ray_cast(tuple(V[i]+N[i]*.002),tuple(N[i]),.05);drop[i]=h[0] is not None and np.linalg.norm(S[i]-[0,.752,.12])<.06
    skin=flesh(V,MF,drop,soft=.0055);ny=J['neck_01'][1];on=V[np.unique(MF)];iH=P.B.index('head')
    def low(p):      # his trunk, up to a lid that the head hides
        d=skin(p);m=p[:,1]>ny-.10;d[m]=np.maximum(d[m],(back(p[m])[:,1]-.745)*R);m=np.abs(p[:,1]-BC[1])<BR_[1]+.08;d[m]=join(d[m],ell(p[m],BC,BR_),.05);return d      # with a round belly over the belt
    def top(p):      # head, beard and hair, one stiff piece, so that no curl is dragged across his chest when he lifts his chin
        s=back(p);k=np.maximum.reduce([skin(p)/R,.712-s[:,1],np.abs(s[:,0])-.096*smooth(s[:,1],.70,.78)-.004,-.10-s[:,2]]);k=join(k,beardmass(s),.006);f=s[:,1]>.55;k[f]=features(k[f],s[f]);k=join(k,BEARD(s),.0014);k=join(k,np.maximum(ell(s,[0,ey-.012,-.022],[.094,.112,.092]),s[:,2]-.004),.006);return join(k,HAIR(s),.0016)*R
    n1,n2={1:(20000,25000),2:(20000,23000),3:(14000,19000)}[STAR];hi=on.max(0)+.05;v1,f1=carve(low,on.min(0)-.03,np.array([hi[0],hd([[0,.76,0]])[0][1],hi[2]]),.0042,n1);w1=share(P.W,v1,V0);w1[:,iH]+=w1[:,P.B.index('jaw')];w1[:,P.B.index('jaw')]=0
    a=hd([[-.135,.585,-.165],[.135,.955,.215]]);v2,f2=carve(top,a.min(0),a.max(0),.0042,n2);w2=np.zeros((len(v2),len(P.B)));w2[:,iH]=1;s=back(v2);return np.vstack([v1,v2]),np.vstack([f1,f2+len(v1)]),np.vstack([facing(low,v1),facing(top,v2)]),np.vstack([w1,w2]),np.r_[np.zeros(len(v1),bool),np.minimum(BEARD(s),HAIR(s))<.0035]
c_=f'/tmp/pat-body{STAR}.pkl'
if KEEP and os.path.exists(c_):bv,bf,bn,bw,hair=pickle.load(open(c_,'rb'))
else:bv,bf,bn,bw,hair=carved();pickle.dump((bv,bf,bn,bw,hair),open(c_,'wb'))
now(f'carved {len(bf)}, {bv[:,1].max():.2f} m tall, hips {J["hips"][1]:.2f}')
exec(open(os.path.join(HERE,'pataikos_dress.py')).read())
