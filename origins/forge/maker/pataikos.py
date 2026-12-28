# The Pataikos, the squat carved figure Phoenician crews set on the prow (Phoenicia): python pataikos.py STAR      (KEEP=1 keeps the carving, KEEP=2 its painting too)
import bpy,sys,os,time,pickle;HERE=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[HERE]
from person import *;from clay import *;from gear import *
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True);KEEP=int(os.environ.get('KEEP') or 0)
FACE={'nose/nose-scale-horiz-incr':.7,'nose/nose-width1-incr':.5,'nose/nose-flaring-incr':.5,'nose/nose-volume-incr':.5,'eyebrows/eyebrows-trans-forward':.8,'eyebrows/eyebrows-angle-down':.5,'cheek/*-cheek-bones-incr':.8,'cheek/*-cheek-volume-incr':.5,'chin/chin-width-incr':.5,'head/head-square':.4}
BODY={'neck/neck-scale-horiz-incr':1.,'neck/neck-scale-depth-incr':.8,'torso/torso-vshape-incr':.35,'torso/torso-muscle-dorsi-incr':.6,'torso/torso-muscle-pectoral-incr':.9,'torso/torso-scale-depth-incr':.7,'torso/torso-scale-horiz-incr':.6,'arms/*-upperarm-shoulder-muscle-incr':1.,'arms/*-upperarm-muscle-incr':1.,'arms/*-lowerarm-muscle-incr':1.,'legs/*-lowerleg-muscle-incr':.8,'legs/*-upperleg-muscle-incr':.8,'stomach/stomach-tone-incr':.7}
P=Person(man(.35,.75,(.75,.25,0),FACE,BODY),head={1:1.70,2:1.70,3:1.76}[STAR],hand=1.42,foot=1.22,thick={'arm_*_01':.020,'arm_*_02':.026,'arm_*_twist':.026,'arm_*_collar':.012,'leg_*_01':.020,'leg_*_02':.030,'leg_*_03':.012,'spine_03':.012,'spine_02':.016,'spine_01':.016,'neck_01':.016});J=P.J
# a man cut short: half his legs taken away and his trunk made broad, as the carvers made him
LEG,FL=.56,.13;HIP=J['hips'][1];NK_=J['neck_01'][1]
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
    def __init__(s,L):s.q=np.vstack([a for a,r in L]);s.r=np.concatenate([np.broadcast_to(r,len(a)) for a,r in L]);s.i=np.repeat(np.arange(len(L)),[len(a) for a,r in L]);s.t=cKDTree(s.q)
    def __call__(s,p):d,i=s.t.query(p,k=6,workers=-1);return (d-s.r[i]).min(1)
    def seam(s,p):      # distance to the groove between one lock and the next, and how far across its lock a place is
        d,i=s.t.query(p,k=48,workers=-1);e=d-s.r[i];b=e.argmin(1);m=e.min(1);o=np.where(s.i[i]==s.i[i][np.arange(len(p)),b][:,None],9.,e).min(1);return (np.minimum(o,.05)-m)*.5,s.i[i][np.arange(len(p)),b],m
def lock(pts,r0,r1,curl=0,side=1,n=34,wave=.0,ph=0.):      # curl: radius of the ringlet it ends in
    C=curve(pts,n);t=np.linspace(0,1,n);T=n_(np.gradient(C,axis=0));sd=n_(np.cross(T,[0,0,1.])+1e-6);C=C+sd*(wave*np.sin(t*9+ph)*t)[:,None];r=r0+(r1-r0)*t
    if curl:
        a=np.linspace(0,1.6*np.pi,22);q=curl*(1-.62*a/a[-1]);e=T[-1];s_=sd[-1]*side;c=C[-1]+s_*curl;C=np.vstack([C,c-s_*(np.cos(a)*q)[:,None]+e*(np.sin(a)*q)[:,None]+np.array([0,0,1.])*(.35*curl*a/a[-1])[:,None]]);r=np.r_[r,np.linspace(r1,r1*.85,22)]
    return C,r
rg=np.random.default_rng(4);B_=[]
for l,(n,ln,z_) in enumerate(((12,.112,-.004),(11,.086,.007),(8,.056,.016))):
    for i in range(n):
        t=(i-(n-1)/2)/((n-1)/2);a=t*1.72;w=np.cos(a*.62);p0=np.array([.086*np.sin(a),.738-.028*np.cos(a)+.040*(1-np.cos(a)),.040+.108*max(np.cos(a),-.1)+z_*.6]);o=n_([np.sin(a)*.5,0,np.cos(a)*.7+.2]);L=ln*(.62+.38*w);p1=p0+o*.012+[0,-L*.45,0];p2=p0*[.93,1,1]+o*.017+[0,-L*.85,0]
        B_.append(lock([p0,p1,p2],.0135,.0098,.0125,1 if t>=0 else -1,wave=.004,ph=i*1.3))
for m in (1,-1):      # the moustache, and what falls from the temples
    for k in range(3):B_.append(lock([[m*.003,.7705+k*.001,.1640],[m*.024,.7735-k*.0030,.1625],[m*(.052+.002*k),.7725-k*.005,.146],[m*(.073+.002*k),.748-k*.009,.124]],.0056,.0056,.0095,m,wave=.001))
    for k in (1,):B_.append(lock([[m*.070,ey+.004-k*.012,.074-k*.012],[m*.078,ey-.022-k*.008,.072-k*.014],[m*.086,.752-k*.006,.068-k*.012]],.0080,.0085,.0095,m,wave=.003,ph=k))
H_=[]
for i in range(17):      # combed back from the brow, over the crown and down on the shoulders
    u=(i-8)/8;a=u*1.27;t=np.linspace(.60+.95*abs(u)**3,3.62,9);rx=.094*np.sin(a);k=np.sqrt(max(.05,1-np.sin(a)**2*.93));C=np.c_[rx*(1+.05*np.sin(t*2)),ey+.026+.084*k*np.sin(t),.032+.122*k*np.cos(t)];e=C[-1];C=np.vstack([C,e+[rx*.10,-.035,-.004],e+[rx*.18,-.066-.018*(i%2),-.010]]);c,r_=lock(C,.0138,.0108,.0120,1 if u>=0 else -1,64,.0030,i*2.1);r_=r_*np.r_[np.linspace(.35,1,12),np.ones(len(r_)-12)];H_.append((c,r_))
BEARD=Locks(B_);HAIR=Locks(H_)
def rbox(p,c,h,r,A=None):q=p-np.asarray(c);q=q if A is None else q@A;q=np.abs(q)-(np.asarray(h)-r);return np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(q.max(1),0)-r
SM_=lambda x:.7425+8.2*x*x      # the line of the grin
MW=.0530
def features(d,s):      # s: in MakeHuman's own head space; distances come back in it too
    q=s.copy();q[:,0]=np.abs(q[:,0]);x=q[:,0]
    for c,r_,k in (([.050,.789,.131],[.025,.021,.025],.010),([0,.8010,.1660],[.0110,.0240,.0150],.009),([0,.7885,.1730],[.0165,.0145,.0180],.009),([.0170,.7865,.1610],[.0100,.0095,.0120],.006),([0,.7300,.145],[.028,.011,.018],.008)):d=join(d,ell(q,c,r_),k)
    d=join(d,path(q,[[.030,SM_(.03)+.040,.156],[.050,SM_(.045)+.020,.146],[.060,SM_(.050)+.002,.132]],[.0048,.0062,.0050]),.006)      # the fold a grin pushes up
    y=q[:,1]-SM_(x);op=np.sqrt(np.clip(1-(x/MW)**2,0,1))*.0135;g=np.maximum(np.abs(y)-op,.128-q[:,2]);d=join(d,np.maximum(np.maximum(np.abs(y)-op-.0052,x-MW-.003),np.abs(q[:,2]-(.1520-6.5*x*x))-.0068),.004);d=cut(d,g,.0022)
    tz=.1475-7.5*x*x
    for r_,(yc,hh) in enumerate(((.0054,.0058),(-.0060,.0050))):
        w=.0088 if r_==0 else .0078;i=np.clip(np.floor(x/w),0,5);cx=(i+.5)*w;a=np.stack([x-cx,q[:,1]-SM_(cx)-yc,q[:,2]-tz+.004],1);d=np.minimum(d,rbox(a,[0,0,0],[w*.47,hh,.0065],.0018))
    # eyes: a plain ball between two heavy lids, under a brow that comes down hard
    E=np.array([ex,ey,ez]);d=cut(d,ell(q,E+[0,-.001,.030],[.0185,.0098,.022]),.003);d=join(d,ell(q,E+[0,0,-.0005],[.0165,.0150,.0150]),.0012)
    d=join(d,path(q,[E+[-.0165,-.003,.0100],E+[-.006,.0072,.0170],E+[.007,.0078,.0155],E+[.0185,-.0005,.0040]],[.0026,.0036,.0036,.0026]),.0018);d=join(d,path(q,[E+[-.0165,-.004,.0100],E+[-.004,-.0092,.0140],E+[.009,-.0080,.0115],E+[.0185,-.0010,.0040]],[.0022,.0030,.0030,.0024]),.0018)
    d=join(d,path(q,[[.0085,ey+.0130,.1610],[.022,ey+.0225,.1580],[.041,ey+.0300,.1450],[.060,ey+.0225,.117]],[.0095,.0115,.0100,.0060]),.004)
    for k,yy in enumerate((.040,.052)):d=d+.0016*np.exp(-((s[:,1]-ey-yy-.10*x-.0016*np.sin(s[:,0]*90+k))/.0022)**2)*(x<.05)*(s[:,2]>.08)
    d=d+.0030*np.exp(-((x-.0050-.10*(q[:,1]-ey-.02))/.0018)**2)*np.exp(-((q[:,1]-ey-.021)/.011)**2)*(s[:,2]>.1)
    e=np.array([.0880,ey-.012,.024]);d=join(d,ell(q,e,[.0085,.0240,.0155]),.004);return cut(d,ell(q,e+[.0065,.002,.003],[.0060,.0150,.0085]),.003)
def carved():
    hand=P.W[:,[i for i,b in enumerate(P.B) if b.startswith(('fist','index','thumb'))]].sum(1);head=P.W[:,[P.B.index('head'),P.B.index('jaw')]].sum(1);V=sharper(V0,MF,14,.45*(1-.85*np.clip(hand*1.5,0,1))*(1-1.*head));drop=np.zeros(len(V),bool)
    for m in (1,-1):drop|=np.linalg.norm(S-[m*ex,ey,ez],axis=1)<.0185
    drop|=(np.abs(S[:,0])>.066)&(S[:,1]>.735)&(S[:,1]<.872)&(S[:,2]>-.03)&(S[:,2]<.082)|(np.linalg.norm(np.abs(S)-[.008,.772,.148],axis=1)<.009)|(np.linalg.norm((S-[0,.7475,.14])*[.45,1.3,.6],axis=1)<.0145)
    t=bvh(V,MF);N=normals(V,MF)
    for i in np.unique(MF):
        if S[i][1]>.70 and S[i][2]>.03 and not drop[i]:h=t.ray_cast(tuple(V[i]+N[i]*.002),tuple(N[i]),.05);drop[i]=h[0] is not None and np.linalg.norm(S[i]-[0,.752,.12])<.06
    skin=flesh(V,MF,drop,soft=.0055);ny=J['neck_01'][1]
    def solid(p):
        d=skin(p);m=p[:,1]>ny-.22
        if m.any():
            s=back(p[m]);k=d[m]/R;f=(s[:,1]>.55)
            if f.any():k[f]=features(k[f],s[f])
            k=join(k,np.minimum(ell(s,[0,.722,.088],[.074,.052,.058]),ell(s,[0,.680,.102],[.056,.044,.044])),.006)
            b=BEARD(s);k=join(k,b,.0016);k=join(k,HAIR(s),.0016);d[m]=k*R
        return d
    b=np.unique(MF);lo,hi=V[b].min(0)-.03,V[b].max(0)+.05;v,f=carve(solid,lo,hi,.0042,{1:44000,2:42000,3:32000}[STAR]);w=share(P.W,v,V0);s=back(v);hr=(np.minimum(BEARD(s),HAIR(s))<.0035)&(v[:,1]>ny-.14);w[hr]=0;w[hr,P.B.index('head')]=1;j_=w[:,P.B.index('jaw')].copy();w[:,P.B.index('head')]+=j_;w[:,P.B.index('jaw')]=0;return v,f,facing(solid,v),w,hr
c_=f'/tmp/pat-body{STAR}.pkl'
if KEEP and os.path.exists(c_):bv,bf,bn,bw,hair=pickle.load(open(c_,'rb'))
else:bv,bf,bn,bw,hair=carved();pickle.dump((bv,bf,bn,bw,hair),open(c_,'wb'))
now(f'carved {len(bf)}, {bv[:,1].max():.2f} m tall, hips {J["hips"][1]:.2f}')
exec(open(os.path.join(HERE,'pataikos_dress.py')).read())
