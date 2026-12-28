# Ugallu, the Great Storm-beast of Babylonia: a man's body, a lion's head, an eagle's feet, a dagger and a mace. His figures stood by doors to keep evil out: python ugallu.py STAR
# One star: clay, as the little figures were, with a short dagger. Two: the storm is in his mane, bronze in both fists. Three: half of him is the storm.
import bpy,sys,os,time,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from person import *;from skin import *;from gear import Surface,Smith,tidy;from robe import *;import bird as bd,clay,beast as be;from sculpt import ell,cap,path,join,cut,curve;from scipy.spatial import cKDTree
from uga_shape import *
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True);k1,k2,k3=[STAR==i for i in (1,2,3)];rng=np.random.default_rng(STAR)
BODY={'torso/measure-shoulder-dist-incr':.55,'neck/neck-scale-horiz-incr':.75,'neck/neck-scale-depth-incr':.6,'torso/torso-vshape-incr':.75,'torso/torso-muscle-dorsi-incr':.8,'torso/torso-muscle-pectoral-incr':.8,'torso/torso-scale-depth-incr':.3,'arms/*-upperarm-shoulder-muscle-incr':.85,'arms/*-upperarm-muscle-incr':1.,'torso/torso-scale-horiz-incr':.55,'arms/*-lowerarm-muscle-incr':.8,'legs/*-lowerleg-muscle-incr':1.,'legs/*-upperleg-muscle-incr':.8,'stomach/stomach-tone-incr':.9}
P=Person(man(.30,.34,(.8,.2,0),{},BODY),head=HEAD,hand=1.38,thick={k:v*{1:.75,2:1.,3:1.15}[STAR] for k,v in {'arm_*_01':.014,'arm_*_02':.016,'arm_*_twist':.014,'arm_*_collar':.010,'leg_*_01':.016,'leg_*_02':.016,'spine_03':.010,'spine_02':.008,'spine_01':.006,'neck_01':.014}.items()});V=P.V;J=P.J
from move import Mover
build_joints(P,STAR);B=P.B;IX=B.index;M0=Mover(P);FG=Figure(f'u{STAR}',B,J);tg=FG.tag+'-';SM=Smith(FG,B,1.4)
F0=np.array(tri_([[c[0] for c in q] for q in P.F['body']]));u_=np.unique(F0);V[u_]=clay.sharper(V,F0,14,.55*(P.S[:,1]<.60))[u_]      # muscles cut deeper
ARM=P.W[:,[IX(b) for b in B if b.startswith(('arm','fist','index','thumb')) and 'collar' not in b]].sum(1);body=Surface(V,F0,P.W);HC=lion(P,STAR);HK=HK_[STAR]
CLAY=G_(178,96,54);SKIN={1:CLAY,2:G_(168,102,54),3:G_(170,110,62)}[STAR];BRONZE=G_(186,128,64);LEATHER=G_(126,84,46);STEEL=G_(66,76,104);PALE=G_(150,164,196);SPARK=G_(255,232,176)
# ------------------------------------------------------------------ skin
def crust(s):      # his left side is turning into weather: shoulder, arm, ribs and thigh
    x,y=s[...,0],s[...,1];return .95*smooth(x+.06*np.sin(y*17)+.04*np.sin(y*41+1),.03,.17)*(1-.75*smooth(-y,.30,.55))
L=dict(skin=SKIN,hair=SKIN*.4,age=.3,dust=.12 if k1 else 0.,dusty=CLAY*1.15,stubble=0.);L.update(dict(crust=crust,stone=STEEL*.95) if k3 else {})
legy=V[:,1]<.135;gone=((P.S[:,1]>.735)&(np.abs(P.S[:,0])<.14))|(legy&(ARM<.1))
skin(P,FG,FG.tag,L,hide=gone,sizes=(256,2048),out=(64,960 if k1 else 1024));FG.p.pop('silk|eye');FG.tex.pop('eye');FG.p.pop('hide|head',None);FG.tex.pop('head',None);now('skin')
# ------------------------------------------------------------------ the lion's head
be.HK=1.48;be.MZ=.86;B0=np.array([0,1.23,.68]);put=lambda v:(np.asarray(v,float)-B0)*(HK/1.48)+HC
def scowl(p):      # a heavier brow, low at the nose, over half-shut lids: he is there to frighten
    q=be._h(p);d=be.head(p)/1.48;d=join(d,path(q,[(.016,.070,.196),(.036,.074,.190),(.064,.087,.170),(.094,.092,.118)],[.013,.0150,.0150,.010]),.010);d=join(d,path(q,[(.034,.0655,.186),(.050,.0700,.182),(.070,.0725,.164),(.088,.070,.134)],[.006,.0085,.0085,.006]),.004);return d*1.48
hv,hf=be.mesh(scowl,(-.34,.96,.42),(.34,1.62,1.20),.0055,{1:9000,2:9000,3:10000}[STAR]);jv,jf=be.mesh(be.jaw,(-.2,.90,.6),(.2,1.22,1.16),.0055,2600);hv,jv=put(hv),put(jv)
if k3:q=(hv-HC)/HK;hf=hf[~((np.linalg.norm((np.abs(q)-[.125,.108,.006])*[1,.9,1],axis=1)<.043)[hf].any(1))]      # his round ears give way to tall ones
FUR={1:G_(204,102,50),2:G_(138,104,74),3:G_(150,114,80)}[STAR];NOSE=G_(62,34,28);LINE=G_(34,22,20);MC0={1:G_(170,90,46),2:G_(84,104,148),3:G_(110,118,150)}[STAR];z1,z2,z3=Noise(3),Noise(11),Noise(23);ec,er=be.eyes(None);ec=[put(c) for c in ec];er*=HK/1.48;EYE=(ec[0]-HC)/HK;ER=er/HK
def face(p,n):
    q=(p-HC)/HK;x,y,z=np.abs(q[:,0]),q[:,1],q[:,2];c=FUR*(1+.07*z1(p,14,2)+.05*z2(p,60))[:,None]
    d=np.stack([x*.8,y+.02,-np.abs(z-.30)],1);st=np.sin((np.arctan2(y-.0,x+.02)*46+z2(p,34)*2.6))*smooth(.27-z,0,.05);h=.0007*st+.0005*z3(p,150);c=c*(1+.07*st)[:,None]
    pale=np.clip(.85*np.exp(-((y+.060)/.024)**2)*smooth(z,.15,.19)*(x>.010)+.9*smooth(-y,.092,.12)*(z>.12)+.8*np.exp(-((x-.062)/.028)**2-((y-.028)/.012)**2)*(z>.1)+.6*np.exp(-((x-.05)/.02)**2-((y-.088)/.012)**2)*(z>.1),0,1);c=c*(1-.55*pale[:,None])+G_(236,212,178)*.55*pale[:,None]
    er_=np.linalg.norm((np.c_[x,y,z]-[.122,.102,.006]),axis=1);ek=smooth(.052-er_,0,.012)[:,None];c=c*(1-.75*ek)+MC0*.75*ek;c=c*(1-.26*np.exp(-(x/.026)**2)*smooth(y,.05,.12)*(z>.08)-.20*smooth(y,.10,.15))[:,None]
    re=np.linalg.norm(np.c_[x,y,z]-EYE,axis=1)-ER;ey=smooth(.0115-re,0,.0055)*(z>.09);tear=np.exp(-((x-.031-.40*(y-.004))/.0042)**2)*smooth(y,.0,.02)*smooth(.062-y,0,.01)*(z>.14)
    zz=.12+(z-.12)/be.MZ;ns=smooth(np.maximum(1-np.linalg.norm(np.c_[x/.040,(y+.004)/.024,(zz-.292)/.030],axis=1),1-np.linalg.norm(np.c_[x/.014,(y+.022)/.022,(zz-.294)/.022],axis=1)),-.05,.10);lip=np.exp(-((y+.082)/.0065)**2)*(z>.11)*(x<.085);wh=np.exp(-((((y+.034+.012*np.sin(x*60))*95)%1-.5)/.20)**2)*np.exp(-((((x+z)*85)%1-.5)/.22)**2)*(x>.022)*(x<.075)*(y<-.030)*(y>-.068)*(z>.18)
    dk=np.clip(.92*ey+.70*tear+.75*lip+.6*wh,0,.95)[:,None];c=c*(1-dk)+LINE*dk;c=c*(1-.92*ns[:,None])+NOSE*.92*ns[:,None]
    if k1:h=h+.0009*z3(p,40);c=c*(1+.05*z3(p,30))[:,None]      # still a little like fired clay
    return c,h,None
Hv=np.vstack([hv,jv]);Hf=np.vstack([hf,jf+len(hv)]);HW=np.vstack([FG.bone('head',len(hv)),FG.bone('jaw',len(jv))]);HN=normals(Hv,Hf);m,i,uv=clay.coat(FG,'face',Hv,Hf,HW,HN,face,1536,704,576,rough=.72,bump=1.);FG.put('hide|face',Hv[m],i,uv,HW[m],None,HN[m])
save(np.full((8,8,3),.95),tg+'plain-c.png');FG.tex['tooth']=dict(c=tg+'plain-c.png',rough=.42,metal=0,size=8)
IR={1:G_(222,150,44),2:G_(120,196,232),3:G_(255,196,70)}[STAR];FG.tex['eye']=dict(rough=.12,metal=0,glow=list((IR*{1:.05,2:.07,3:.16}[STAR]).astype(float)))
for c in ec:b,bq=boss(er,420,1.);z=(b/er)@n_(np.array([np.sign(c[0])*.30,.04,1.]));FG.put('silk|eye',b+c,bq,None,'head',np.where((z>.945)[:,None],G_(8,5,5),np.where((z>.72)[:,None],IR,G_(60,34,24))))
for a,b,r,n in be.teeth():X,F,U,N=tube(bez([put(a),put((a+b)/2+[0,0,.004]),put(b)],6),r*HK/1.48*np.array([1,.96,.85,.65,.38,.05]),6);FG.put('hide|tooth',X,F,U,n,G_(236,216,186),N)
save(np.full((8,8,3),.9),tg+'tongue-c.png');FG.tex['tongue']=dict(c=tg+'tongue-c.png',rough=.85,metal=0,size=8);X,F,U,N=tube(bez([put(t) for t in be.tongue()],8),HK*np.array([.030,.032,.033,.033,.031,.027,  .024,.014]),9,flat=.36,u0=np.array([1.,0,0]));FG.put('hide|tongue',X,F,U,'jaw',G_(120,52,46),N);now('head')
# ------------------------------------------------------------------ hair, in thick grooved locks
def strands(r,g):n=512;s=nd.gaussian_filter(r.normal(size=(n,n)),(70,2.2),mode='wrap');s/=s.std();t=nd.gaussian_filter(r.normal(size=(n,n)),(60,7),mode='wrap');t/=t.std();return np.clip(.74+.13*s+.12*t,.2,1.1)[...,None]*np.array([1,.99,.98]),s*1.6+t*3
clay.tile(tg+'mane',FG.tex,strands,size=416,rough=.66 if not k1 else .8,bump=.55);FG.tex['mane']=FG.tex.pop(tg+'mane');MN='hide|mane'
MC={1:(G_(186,92,42),G_(232,142,72)),2:(G_(70,92,138),G_(150,178,216)),3:(G_(92,102,138),G_(196,196,214))}[STAR]
ks=(V[F0][:,:,1].min(1)>1.18)&(ARM[F0].max(1)<.75)&(~gone[F0].any(1));au,ai=np.unique(F0[ks],return_inverse=True);av=np.vstack([hv,V[au]]);af=np.vstack([hf,ai.reshape(-1,3)+len(hv)]);aw=np.vstack([FG.bone('head',len(hv)),P.W[au]]);AN=normals(av,af);tree=bvh(av,af);isb=np.arange(len(av))>=len(hv);q=(av-HC)/HK
def manew(X,w0):      # the ends of the locks follow what hangs
    d=X-HC;back=smooth(-d[:,2],.10,.24)*smooth(-d[:,1],-.12,.05);low=smooth(-d[:,1],.16,.32);W=np.repeat(w0[None],len(X),0)*(1-back)[:,None];W[:,IX('mane_1')]+=back*(1-low);W[:,IX('mane_2')]+=back*low
    if STAR>1:s=smooth(d[:,0],.19,.33)*smooth(d[:,1],-.26,-.10);f=smooth(d[:,0],.34,.52);W*=(1-s)[:,None];W[:,IX('stream_1')]+=s*(1-f);W[:,IX('stream_2')]+=s*f
    return W
def lock(root,nor,flow,L,w,w0,wind,lift,fall,curl,rows,sides,shade=1.,puff=.22):
    d=n_(flow+nor*lift);p=root-nor*.010;pts=[p.copy()];nn=nor.copy();ns=[nn];st=L/(rows-1);ph=rng.uniform(0,6.28)
    for s in range(rows-1):
        t=s/(rows-1);d=n_(d+np.array([0,-1.,0])*fall/rows*1.6+wind*(t**1.2)*2.2/rows-nn*.10*(s>rows*.35));p=p+d*st;h=tree.find_nearest(tuple(p))
        if h[0] is not None:
            q_=np.array(h[0]);m=np.array(h[1]);g=(p-q_)@m;need=w*puff
            if g<need and np.linalg.norm(p-q_)<.12:p=p+m*(need-g);nn=n_(nn*.5+m*.5)
        pts.append(p.copy());ns.append(nn)
    pts=np.array(pts);t=np.linspace(0,1,rows);T=n_(np.gradient(pts,axis=0));lat=n_(np.cross(T,np.array(ns)));pts=pts+lat*(curl*L*np.sin(t*5.6+ph)*t)[:,None]+np.array(ns)*(curl*.5*L*np.cos(t*6.+ph)*t)[:,None];R=w*.5*np.where(t<.4,.62+.38*np.sin(t/.4*np.pi/2),np.cos((t-.4)/.6*np.pi/2)**.70)+.0010
    X,F,U,N=tube(pts,R,sides,lambda v,a:.16*np.cos(3*a+ph)*(1-v*.4)-.03,.55,u0=lat[0]);k=np.clip(.12+.70*U[:,1]+.25*np.cos(3*U[:,0]*6.283+ph)+rng.normal()*.16,0,1)[:,None];FG.put(MN,X,F,np.c_[U[:,0]*1.0,U[:,1]*L*1.6]+rng.random(2),manew(X,w0),(MC[0]*(1-k)+MC[1]*k)*shade*(.55+.45*smooth(U[:,1],0,.35))[:,None],N)
r_=np.hypot(q[:,0]/1.,(q[:,1]-.02)/1.12);skull=(~isb)*(smooth(-q[:,2],-.112,-.085)*(q[:,1]>.100)+smooth(-q[:,2],-.045,-.020)*(q[:,1]>-.14));skull=np.clip(skull,0,1)
if not k3:skull=skull*(np.linalg.norm((np.abs(q)-[.120,.100,.010]),axis=1)>.050)
b_=av[:,1]-({1:1.42,2:1.405,3:1.40}[STAR]-.05*np.abs(av[:,0])/.2);neck=isb*smooth(b_,-.02,.03)*(np.abs(av[:,0])<{1:.15,2:.20,3:.20}[STAR])
def mantle(mask,gap,Lr,wr,wind,lift,fall,curl,rows,sides,seed,shade=1.):
    pt,f,b=scatter(av,af,mask,gap,seed)
    for p,fa,bb in sorted(zip(pt,f,b),key=lambda z:-abs(z[0][2]-HC[2])*0-z[0][1]*0+z[0][2]):
        n=n_(np.einsum('i,ij->j',bb,AN[af[fa]]));w0=np.einsum('i,ij->j',bb,aw[af[fa]]);d=p-HC;fl=n_(d*[1,1,.25])*.55+np.array([0,-.30+.55*smooth(d[1],.02,.14),-.62]);fr=p[1]<HC[1]-.17
        if fr:fl=np.array([np.sign(d[0])*.12,-1.,.12])
        fl=fl-n*(fl@n)*.9;lock(p,n,n_(fl)+rng.normal(size=3)*.10,rng.uniform(*Lr)*(.62 if fr and p[2]>0 and k1 else .85 if fr else 1),rng.uniform(*wr),w0,wind,lift,fall,curl,rows,sides,shade)
    return len(pt)
Z=np.zeros(3)
if k1:c=mantle(neck,.036,(.17,.23),(.042,.058),Z,.35,.35,.07,7,7,7,.92)+mantle(skull,.036,(.13,.19),(.044,.060),Z,.60,.45,.08,7,7,8)
if k2:w=np.array([.55,.05,-.20]);c=mantle(neck,.044,(.19,.27),(.056,.076),w*.3,.40,.35,.11,8,7,7,.86)+mantle(skull,.036,(.26,.40),(.056,.078),w,.62,.20,.14,9,8,8)+mantle(skull*(q[:,0]>.03),.050,(.44,.62),(.050,.066),w*1.5,.60,.06,.14,11,8,9)
if k3:w=np.array([.55,.02,-.22]);c=mantle(neck,.044,(.20,.30),(.056,.078),w*.3,.40,.35,.13,8,7,7,.86)+mantle(skull,.036,(.26,.40),(.048,.068),w,.62,.22,.14,9,8,8)+mantle(skull*(q[:,0]>.03),.050,(.44,.64),(.050,.068),w*1.4,.75,.0,.13,11,7,9)
for i in range({1:26,2:40,3:40}[STAR]):      # the nape, where the head and the back meet
    a=np.pi+(((i*.618)%1)-.5)*4.0;y=HC[1]-.05-.13*((i*.382)%1);n=np.array([np.sin(a),0,np.cos(a)]);p=np.array([0,y,HC[2]-.02])+n*[.088,1,.092];w0=FG.bone('head',1)[0]*.6+FG.bone('neck_01',1)[0]*.4;lock(p,n,np.array([n[0]*.3,-1.,-.35]),{1:.19,2:.30,3:.32}[STAR]*rng.uniform(.8,1.15),{1:.056,2:.070,3:.070}[STAR],w0,Z if k1 else np.array([.25,0,-.05]),.45,.3,.10,8,7,.85)
for sg in (1,-1):      # the short hair that joins the cheeks to the mane, and the beard
    for k in range(30):
        kk=(k%15)/14;y=.100-.205*kk;h=tree.ray_cast(tuple(HC+np.array([sg*.4,y,.060+.034*kk+.028*(k>14)])*HK),(-sg,0,0),1.)
        if h[0] is None:continue
        p=np.array(h[0]);n=np.array(h[1]);lock(p,n,np.array([sg*.45,-.40+.5*(kk<.3),-.8]),{1:.12,2:.16,3:.16}[STAR]*rng.uniform(.8,1.2),.040,FG.bone('head',1)[0],Z,.35,.3,.06,6,6)
for i in range(16):a=i*2.4;o=np.sqrt((i+.5)/16);p=put([.034*np.cos(a)*o*1.48,1.23-.140*1.48,.68+(.12+(.205-.12)*be.MZ+.030*np.sin(a)*o)*1.48]);X,F,U,N=tube(bez([p+[0,.012,0],p+[0,-.03,.012],p+[p[0]*.2,-.075-.03*rng.random(),.0]],6),.012*np.array([.8,1.1,1.1,.9,.55,.05]),6);FG.put(MN,X,F,U*[1,.2]+rng.random(2),'jaw',(MC[1]*.6+FUR*.4)*rng.uniform(.8,1.1),N)
now(f'mane {c}')
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'uga_more.py')).read())
clay.settle(FG,20,.16,.34,skip=('silk|eye','hide|spark'));bd.footing(FG);FG.out();json.dump(dict(up=P.UP,order=P.B,hands={k:{a:list(map(float,b)) for a,b in v.items()} for k,v in M0.hand.items()}),open(FG.tag+'-bones.json','w'));now('done')
