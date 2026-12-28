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
skin(P,FG,FG.tag,L,hide=gone,sizes=(256,2048),out=(64,896 if k1 else 1024));FG.p.pop('silk|eye');FG.tex.pop('eye');FG.p.pop('hide|head',None);FG.tex.pop('head',None);now('skin')
# ------------------------------------------------------------------ the lion's head
be.HK=1.48;be.MZ=.86;B0=np.array([0,1.23,.68]);put=lambda v:(np.asarray(v,float)-B0)*(HK/1.48)+HC
def scowl(p):      # a stern old lion: a heavy level brow over half-shut eyes, a broad deep muzzle, lips that meet, round ears standing up
    q=be._h(p);d=be.head(p)/1.48;d=join(d,path(q,[(.050,-.006,.150),(.053,-.034,.205),(.046,-.050,.250)],[.050,.046,.040]),.018)
    d=join(d,path(q,[(.0,.078,.186),(.030,.0765,.190),(.062,.0800,.176),(.096,.082,.126)],[.012,.0165,.0165,.011]),.010);d=join(d,path(q,[(.034,.0615,.187),(.050,.0635,.184),(.070,.0645,.166),(.088,.063,.136)],[.006,.0085,.0085,.006]),.004)
    if not k3:ear=np.array([.128,.122,.030]);d=join(d,ell(q,ear,(.050,.052,.026)),.012);d=cut(d,ell(q,ear+[.002,.004,.024],(.035,.037,.026)),.007)
    return d*1.48
hv,hf=be.mesh(scowl,(-.34,.96,.42),(.34,1.62,1.20),.0055,{1:9000,2:9000,3:10000}[STAR]);jv,jf=be.mesh(be.jaw,(-.2,.90,.6),(.2,1.22,1.16),.0055,2600);jq=jv/1.0;jq[:,1]=np.where(jq[:,1]<1.23-.112*1.48,1.23-.112*1.48+(jq[:,1]-1.23+.112*1.48)*.50,jq[:,1]);hv,jv=put(hv),put(jq+[0,.012*1.48,.004])
if k3:q=(hv-HC)/HK;hf=hf[~((np.linalg.norm((np.abs(q)-[.125,.108,.006])*[1,.9,1],axis=1)<.043)[hf].any(1))]      # his round ears give way to tall ones
FUR={1:G_(204,102,50),2:G_(138,104,74),3:G_(150,114,80)}[STAR];NOSE=G_(62,34,28);LINE=G_(34,22,20);MC0={1:G_(170,90,46),2:G_(84,104,148),3:G_(110,118,150)}[STAR];z1,z2,z3=Noise(3),Noise(11),Noise(23);ec,er=be.eyes(None);ec=[put(c) for c in ec];er*=HK/1.48*.94;EYE=(ec[0]-HC)/HK;ER=er/HK
def face(p,n):
    q=(p-HC)/HK;x,y,z=np.abs(q[:,0]),q[:,1],q[:,2];c=FUR*(1+.07*z1(p,14,2)+.05*z2(p,60))[:,None]
    d=np.stack([x*.8,y+.02,-np.abs(z-.30)],1);st=np.sin((np.arctan2(y-.0,x+.02)*46+z2(p,34)*2.6))*smooth(.27-z,0,.05);h=.0004*st+.0005*z3(p,150);c=c*(1+.05*st)[:,None]
    pale=np.clip(.85*np.exp(-((y+.060)/.024)**2)*smooth(z,.15,.19)*(x>.010)+.9*smooth(-y,.092,.12)*(z>.12)+.8*np.exp(-((x-.062)/.028)**2-((y-.028)/.012)**2)*(z>.1)+.6*np.exp(-((x-.05)/.02)**2-((y-.088)/.012)**2)*(z>.1),0,1);c=c*(1-.55*pale[:,None])+G_(236,212,178)*.55*pale[:,None]
    er_=np.linalg.norm((np.c_[x,y,z]-[.128,.124,.050]),axis=1);ek=smooth(.044-er_,0,.012)[:,None];c=c*(1-.75*ek)+MC0*.75*ek;c=c*(1-.26*np.exp(-(x/.026)**2)*smooth(y,.05,.12)*(z>.08)-.20*smooth(y,.10,.15))[:,None]
    re=np.linalg.norm(np.c_[x,y,z]-EYE,axis=1)-ER;ey=smooth(.0115-re,0,.0055)*(z>.09);tear=np.exp(-((x-.031-.40*(y-.004))/.0042)**2)*smooth(y,.0,.02)*smooth(.062-y,0,.01)*(z>.14)
    zz=.12+(z-.12)/be.MZ;ns=smooth(np.maximum(1-np.linalg.norm(np.c_[x/.040,(y+.004)/.024,(zz-.292)/.030],axis=1),1-np.linalg.norm(np.c_[x/.014,(y+.022)/.022,(zz-.294)/.022],axis=1)),-.05,.10);lip=np.exp(-((y+.082)/.0065)**2)*(z>.11)*(x<.085);wh=np.exp(-((((y+.034+.012*np.sin(x*60))*95)%1-.5)/.20)**2)*np.exp(-((((x+z)*85)%1-.5)/.22)**2)*(x>.022)*(x<.075)*(y<-.030)*(y>-.068)*(z>.18)
    dk=np.clip(.92*ey+.70*tear+.75*lip+.6*wh,0,.95)[:,None];c=c*(1-dk)+LINE*dk;c=c*(1-.92*ns[:,None])+NOSE*.92*ns[:,None]
    if k1:h=h+.0009*z3(p,40);c=c*(1+.05*z3(p,30))[:,None]      # still a little like fired clay
    return c,h,None
Hv=np.vstack([hv,jv]);Hf=np.vstack([hf,jf+len(hv)]);HW=np.vstack([FG.bone('head',len(hv)),FG.bone('jaw',len(jv))]);HN=normals(Hv,Hf);m,i,uv=clay.coat(FG,'face',Hv,Hf,HW,HN,face,1536,704,576,rough=.72,bump=1.);FG.put('hide|face',Hv[m],i,uv,HW[m],None,HN[m])
save(np.full((8,8,3),.95),tg+'plain-c.png');FG.tex['tooth']=dict(c=tg+'plain-c.png',rough=.42,metal=0,size=8)
IR={1:G_(244,166,44),2:G_(120,196,232),3:G_(255,196,70)}[STAR];FG.tex['eye']=dict(rough=.12,metal=0,glow=list((IR*{1:.20,2:.14,3:.16}[STAR]).astype(float)))
for c in ec:b,bq=boss(er,420,1.);z=(b/er)@n_(np.array([np.sign(c[0])*.30,.04,1.]));FG.put('silk|eye',b+c,bq,None,'head',np.where((z>.945)[:,None],G_(8,5,5),np.where((z>.72)[:,None],IR,G_(60,34,24))))
for a,b,r,n in [t for t in be.teeth() if t[2]>.0075*1.48 and t[3]=='head'][::1]:b=a+(b-a)*.55;a=a-[0,0,.012];b=b-[0,0,.012];X,F,U,N=tube(bez([put(a),put((a+b)/2+[0,0,.004]),put(b)],6),r*HK/1.48*np.array([1,.96,.85,.65,.38,.05]),6);FG.put('hide|tooth',X,F,U,n,G_(236,216,186),N)
X,F,U,N=tube(bez([put(t) for t in be.tongue()],8),HK*np.array([.030,.032,.033,.033,.031,.027,  .024,.014]),9,flat=.36,u0=np.array([1.,0,0]));FG.put('hide|tooth',X,F,U,'jaw',G_(120,52,46),N);now('head')
bvh_head=bvh(hv,hf);exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'uga_mane.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'uga_more.py')).read())
clay.settle(FG,20,.16,.34,skip=('silk|eye','hide|spark'));bd.footing(FG);FG.out();json.dump(dict(up=P.UP,order=P.B,hands={k:{a:list(map(float,b)) for a,b in v.items()} for k,v in M0.hand.items()}),open(FG.tag+'-bones.json','w'));now('done')
