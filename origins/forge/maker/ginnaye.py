# The Ginnaye, the kindly guardians of the villages in the desert round Palmyra (relief of Beth Phasiel, AD 191): python ginnaye.py STAR      (KEEP=1 keeps the painted skin)
# One star: one lean spearman with a broken shield. Two: three abreast with shields that match. Three: five in one line behind a single great shield, the sun behind their heads.
# Every man is the same body in the same few pictures, with a face of his own; at two and three stars each keeps only the joints that show, so five of them move for the price of two.
import bpy,sys,os,time,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from rags import *;from skin import skin
from move import Mover,eu
HERE=os.path.dirname(os.path.abspath(__file__));STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True);KEEP=int(os.environ.get('KEEP') or 0);v3=lambda *a:np.array(a,float)
from ginnaye_line import MEN,STAND,LINKS,FACES,KEEP_,INTO,GREAT
TAG=f'j{STAR}'
BASE={'eyebrows/eyebrows-trans-down':.4,'eyebrows/eyebrows-trans-forward':.7,'eyebrows/eyebrows-angle-down':.6,'cheek/*-cheek-bones-incr':.6,'mouth/mouth-angles-down':.35,'eyes/*-eye-height2-decr':.3,'nose/nose-scale-depth-incr':.35,'nose/nose-hump-incr':.3,'chin/chin-prominent-incr':.35,'mouth/mouth-laugh-lines-in':.4}
BODY={'neck/neck-scale-horiz-incr':.3,'torso/measure-shoulder-dist-incr':.1,'torso/torso-vshape-incr':.3,'arms/*-lowerarm-muscle-incr':.5,'legs/*-lowerleg-muscle-incr':.4}
lean=STAR==1
if lean:BODY={'neck/neck-scale-horiz-incr':.2,'arms/*-lowerarm-muscle-incr':.3,'torso/torso-scale-horiz-decr':.3}
def thin(m):      # a lean man: sinew and no fat
    return m if not lean else {**{k:v for k,v in m.items() if 'universal' not in k},**{f'macrodetails/universal-male-{a}-{k}weight':w*q for a,w in (('old',.55),('young',.45)) for k,q in (('averagemuscle-min',.55),('maxmuscle-min',.30),('averagemuscle-average',.15))}}
def person(face):return Person(thin(man({1:.55,2:.42,3:.42}[STAR],{1:.04,2:.42,3:.45}[STAR],{1:(.30,.62,.08),2:(.62,.33,.05),3:(.62,.33,.05)}[STAR],{**BASE,**face},BODY)),head={1:1.10,2:1.20,3:1.20}[STAR],hand={1:1.22,2:1.38,3:1.38}[STAR],foot=1.06 if lean else 1.18,height=None,thick={'arm_*_01':.004,'arm_*_02':.007,'arm_*_twist':.007,'neck_01':.004} if lean else {'arm_*_02':.010,'arm_*_twist':.012,'neck_01':.010,'leg_*_02':.006})
P=person(FACES[0]);J=P.J;F_=np.array(tris([[c[0] for c in q] for q in P.F['body']]));ix=lambda *k:[i for i,b in enumerate(P.B) if b.startswith(k)]
_h=P.W[:,ix('fist','index','thumb','head','jaw')].sum(1);V=P.V+(P.V-eased(P.V,F_,14))*({1:1.5,2:.6,3:.6}[STAR]*(1-np.clip(_h*1.3,0,1)))[:,None];P.V=V
SK={1:G_(146,98,68),2:G_(122,78,52),3:G_(124,79,52)}[STAR];HAIR=G_(46,34,28) if lean else G_(34,26,22);ROBE={1:G_(178,132,82),2:G_(146,113,79),3:G_(150,115,79)}[STAR];SASH=ROBE*[.60,.52,.50];BRONZE={1:G_(196,152,92),2:G_(172,112,76),3:G_(170,108,72)}[STAR];SHOE=G_(112,68,36);WOOD=G_(112,78,50)
M0=Mover(P,(),STAND(0));NK=J['neck_01'];TOPK=J['spine_01'][1]+.045;HEM={1:.27,2:.24,3:.22}[STAR]
FG=Figure(TAG,P.B,P.J);SM=Smith(FG,P.B,1.3);R=Rags(FG,SM,P,V,F_,P.W,('hair','grain'))
def woven(r,g):      # homespun: a coarse weave gone soft, creased and dusty
    n=512;y,x=np.mgrid[:n,:n];w=np.sin(x*np.pi/3.2)*np.where((y//3.2)%2<1,1,-1);cr=g((30,5))+.6*g((10,3));d=smooth(g(24)+.4*g(7),.4,1.7);return (.88+.03*g(30)+.03*g(5)+.06*w+.022*cr-.055*d)[...,None]*np.array([1,.985,.955]),1.4*w+1.5*cr+.5*g(3)
def worn(r,g):      # thin old cloth: fine upright threads, faded in streaks, with nothing soft about it
    n=512;y,x=np.mgrid[:n,:n];w=np.sin(x*np.pi/2)*.5+np.sin(y*np.pi/2)*.3;st=g((60,2.2));sl=g((90,9));return (.89+.038*sl+.030*st+.035*w)[...,None]*np.array([1,.985,.955]),.45*st+.45*w
tile(TAG+'-mud',FG.tex,woven if STAR==1 else worn,512,{1:448,2:512,3:448}[STAR],.90 if STAR==1 else .95,.34 if STAR==1 else .30,two=1)
FG.tex['blade']=dict(rough=.30,metal=.62)      # the spear points: clean, sharpened bronze
FG.tex['mud']=FG.tex['headwrap']=FG.tex.pop(TAG+'-mud')
def stripes(n=512):      # their trousers: bands of woven pattern down the leg, as on the reliefs of Palmyra
    r=np.random.default_rng(7);y,x=np.mgrid[:n,:n]/n;g=lambda s_:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(n,n)),s_,mode='wrap'));red,cream,blue,ochre=G_(128,52,34),G_(206,176,122),G_(46,58,76),G_(170,118,52);c=np.ones((n,n,3))*G_(120,86,52);H=np.zeros((n,n))
    def band(a,b,col,m=1.):nonlocal c,H;k=((y>=a)&(y<b))*1.*m;k=np.asarray(k,float);c=c*(1-k[...,None])+np.asarray(col)*k[...,None];H=H+k*.8
    for i in range(4):
        o=i/4;u=(y-o)/.25;X=x*8
        band(o+.010,o+.022,cream);band(o+.028,o+.036,red);t=np.abs((X%1)-.5)*2;w=np.clip((y-o-.040)/.060,0,1);inb=(y>o+.040)&(y<o+.100);band(o+.040,o+.100,[red,blue,red,ochre][i]);z=np.abs(w*2-1);band(o+.040,o+.100,cream,((np.abs(t+z-1)<.20)|(t+z>1.75))*1.);band(o+.104,o+.112,ochre);band(o+.118,o+.130,cream);X2=x*16;t2=(X2%1);band(o+.140,o+.176,[blue,red,ochre,red][i]);band(o+.146,o+.170,cream,(np.abs(t2-.5)+np.abs((y-o-.158)/.024)<.46)*1.);band(o+.182,o+.190,cream);band(o+.196,o+.200,red);q=(y-o-.224)/.012;band(o+.205,o+.243,ochre*np.array([.75,.7,.65]),(np.abs(q-np.sin(x*2*np.pi*12)*.9)<.55)*1.)
    w=np.sin(x*n*np.pi/2.7)*np.where((y*n//2.7)%2<1,1,-1);c=c*(1+.10*w+.06*g(20)+.05*g((3,1.2)))[...,None]*(1-.22*smooth(g(30),.3,1.6))[...,None];h=nd.gaussian_filter(H,.8)*1.5+1.2*w+.8*g((14,3));gx,gy=(np.roll(h,-1,1)-np.roll(h,1,1))*.16,(np.roll(h,-1,0)-np.roll(h,1,0))*.16;z=1/np.sqrt(1+gx**2+gy**2);save(np.clip(c,0,1),TAG+'-band-c.png');save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),TAG+'-band-n.png');FG.tex['band']=dict(c=TAG+'-band-c.png',n=TAG+'-band-n.png',rough=.9,metal=0,size=512,bumps=384,two=1)
def bronze(r,g):      # beaten bronze, gone brown and red in the hollows, rubbed bright on the high places
    n=512;pt=r.random((150,2))*n;al=np.vstack([pt+[i*n,j*n] for i in (-1,0,1) for j in (-1,0,1)]);y,x=np.mgrid[:n,:n];d=cKDTree(al).query(np.stack([x+g(12)*4,y+g(12)*4],-1).reshape(-1,2))[0].reshape(n,n)/n*12;ham=-np.minimum(d,1)**2;rust=smooth(g(34)+.6*g(11)+.25*g(3),.0,1.5);sc=np.zeros((n,n))
    for _ in range(46):
        a=r.uniform(0,np.pi);cx,cy=r.random(2)*n;L=r.uniform(20,110);dx=(x-cx+n/2)%n-n/2;dy=(y-cy+n/2)%n-n/2;s=dx*np.cos(a)+dy*np.sin(a);t=-dx*np.sin(a)+dy*np.cos(a);sc=np.maximum(sc,np.exp(-(t/1.3)**2)*smooth(L/2-np.abs(s),0,10)*r.uniform(.4,1))
    c=np.array([1.,.93,.80])*(.86+.10*g(20)+.05*g(4)+.14*ham)[...,None];c=c*(1-rust[...,None])+np.array([.70,.62,.55])*(1+.06*g(6))[...,None]*rust[...,None];c=c*(1-.35*smooth(g(9),1.2,2.2)[...,None]*np.array([1,.8,.75]));c=c*(1+.40*sc)[...,None];return c,3.2*ham+.5*g(2)*rust+.8*g(3)*rust-2.2*sc
tile(TAG+'-beaten',FG.tex,bronze,512,512,.46,.55);FG.tex['beaten']=FG.tex.pop(TAG+'-beaten');FG.tex['beaten']['metal']=.6
if STAR>1:stripes()
# ------------------------------------------------------------------ joints for the cloth
if STAR==1:R.joints(TOPK,HEM)
else:
    for S,m in (('L',1),('R',-1)):
        for k in range(LINKS):P.add(f'tail_{S}_{k+1}','hips' if k==0 else f'tail_{S}_1',v3(m*(.20+.06*k),TOPK-.10-.36*k,-.10-.04*k))
P.W=np.c_[P.W,np.zeros((len(P.W),len(P.B)-P.W.shape[1]))] if P.W.shape[1]<len(P.B) else P.W;R.W=P.W;FG.B=SM.B=P.B;B=P.B
W1=lambda n:FG.bone(n,1)[0];pick=lambda n,k:np.repeat(W1(n)[None],k,0);arm=R.arm;BODYT=bvh(V,F_)
# ------------------------------------------------------------------ skin: one set of pictures for every man
TROU=STAR>1
hid=((V[:,1]<NK[1]-(-.01 if TROU else .16))&(V[:,1]>({1:.66,2:.02,3:-1.}[STAR]))&(arm<{1:.05,2:.9,3:.9}[STAR]))
if TROU:hid|=(P.W[:,ix('arm_L_01','arm_R_01','arm_L_collar','arm_R_collar')].sum(1)>.35)|(V[:,1]<.14);hid|=(arm<.1)&(V[:,1]<NK[1]+.01)
if TROU:      # the forearm inside the sleeve, down to a hand's length from the cuff
    for S in 'LR':a,b=J[f'arm_{S}_02'],J[f'arm_{S}_03'];hid|=(P.W[:,ix(f'arm_{S}_02',f'arm_{S}_twist')].sum(1)>.5)&((V-a)@(b-a)/((b-a)@(b-a))<.52)
if TROU:_q=(V-J['head'])/P.head+J['head']+[0,P.g,0];hid|=(_h>.8)&(arm<.1)&((_q[:,1]>P.S[:,1][P.W[:,B.index('head')]>.5].max()-.062)|((_q[:,2]<.035)))
_c=f'/tmp/gin-skin{STAR}.pkl'
if KEEP and os.path.exists(_c):a,b,P.eye=pickle.load(open(_c,'rb'));[FG.p.setdefault(k,[]).extend(l) for k,l in a.items()];FG.tex.update(b)
else:
    t0=set(FG.tex);p0=set(FG.p);skin(P,FG,TAG,dict(skin=SK,hair=HAIR,age={1:.95,2:.62,3:.62}[STAR],dust={1:.30,2:.12,3:.12}[STAR],dusty=G_(170,132,90),stubble={1:.80,2:1.,3:1.}[STAR],iris=G_(72,44,26)),hide=hid,sizes=(1024,2048),out=({1:512,2:640,3:640}[STAR],{1:896,2:512,3:512}[STAR]),seed=3);pickle.dump(({k:v for k,v in FG.p.items() if k not in p0},{k:v for k,v in FG.tex.items() if k not in t0},P.eye),open(_c,'wb'))
EYEAT=P.hd(P.eye)[1]
for k,l in FG.p.items():      # the courts are lit from above and behind: his face carries a little light of its own
    if k=='hide|head':
        for i,q in enumerate(l):c=np.broadcast_to(np.asarray(q[5],float),(len(q[0]),3));w=smooth(q[0][:,1],P.hd([0,.69,.1])[1],P.hd([0,.74,.1])[1])*smooth(q[0][:,2],.0,.10);l[i]=(*q[:5],c*(1+(1.35 if lean else .85)*w)[:,None])
now('skin')
exec(open(os.path.join(HERE,'ginnaye_dress.py')).read());now('dressed')
if STAR==1:OUT=FG
else:exec(open(os.path.join(HERE,'ginnaye_rank.py')).read())
if not os.environ.get('QUICK'):settle(OUT,n=14 if STAR==1 else 44,far=.20,dark=.30,skip=('silk|eye','hide|head','silk|ray'))
OUT.out();json.dump(dict(up=UPS,order=OUT.B,man=dict(J={k:list(map(float,v)) for k,v in P.J.items()},UP=P.UP,B=P.B) if STAR>1 else None),open(TAG+'-bones.json','w'));print({k:sum(len(q[1]) for q in l) for k,l in OUT.p.items()},len(OUT.B),'joints');now('done')
