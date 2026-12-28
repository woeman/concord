# The Serpent of Bel's Temple (Palmyra, a carved beam of AD 32: the gods fight a monster with snakes for legs): a broken statue on two stone snakes;
# a scaled fighter on four, a trident broken off in his shoulder; a giant on eight, his face lost in a helmet of coils, a beam of the temple on his back.
# python belserpent.py STAR      (KEEP=1 keeps the carved and painted body, QUICK=1 leaves out the soft shading)
import bpy,sys,os,time,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from viper import *;from person import *;from gear import *
from clay import flesh,carve as solid,facing,share,Craze,coat,sharper,eased,rings
from skin import skin
from move import Mover
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True);KEEP=int(os.environ.get('KEEP') or 0);v3=lambda *a:np.array(a,float);NZ=[Noise(290+i) for i in range(5)];rg=np.random.default_rng(12)
# ------------------------------------------------------------------ the man
FACE={'nose/nose-hump-incr':.25,'nose/nose-scale-vert-incr':.25,'nose/nose-scale-depth-incr':.30,'nose/nose-scale-horiz-incr':.15,'eyebrows/eyebrows-trans-forward':.8,'eyebrows/eyebrows-angle-down':.85,'eyebrows/eyebrows-trans-down':.35,'cheek/*-cheek-bones-incr':.7,'cheek/*-cheek-volume-decr':.45,'chin/chin-width-incr':.6,'chin/chin-prominent-incr':.45,'head/head-square':.35,'head/head-rectangular':.25,'eyes/*-eye-height2-decr':.40,'mouth/mouth-angles-down':.35,'mouth/mouth-scale-horiz-incr':.2}
big={1:.72,2:1.0,3:1.2}[STAR]
BODY={'neck/neck-scale-horiz-incr':.9*big,'neck/neck-scale-depth-incr':.8*big,'torso/torso-vshape-incr':.8*big,'torso/torso-muscle-dorsi-incr':1.*big,'torso/torso-muscle-pectoral-incr':1.*big,'torso/torso-scale-depth-incr':.5*big,'arms/*-upperarm-shoulder-muscle-incr':1.*big,'arms/*-upperarm-muscle-incr':1.15*big,'torso/torso-scale-horiz-incr':.55*big,'arms/*-lowerarm-muscle-incr':1.1*big,'legs/*-upperleg-muscle-incr':.5*big,'stomach/stomach-tone-incr':1.}
fat={1:.35,2:.8,3:1.5}[STAR]
P=Person(man({1:.30,2:.38,3:.40}[STAR],{1:.22,2:.30,3:.42}[STAR],(.75,.25,0),FACE,BODY),head={1:1.12,2:1.14,3:1.30}[STAR],hand={1:1.2,2:1.34,3:1.50}[STAR],thick={k:v*fat for k,v in {'arm_*_01':.014,'arm_*_02':.018,'arm_*_twist':.018,'arm_*_collar':.012,'spine_03':.012,'spine_02':.010,'spine_01':.008,'neck_01':.018}.items()});J=P.J;S0=P.S
MF=np.array(tris([[c[0] for c in q] for q in P.F['body']]));ix=lambda *k:[i for i,b in enumerate(P.B) if b.startswith(k)];_h=P.W[:,ix('fist','index','thumb')].sum(1);_hd=P.W[:,ix('head','jaw')].sum(1);ARM0=P.W[:,[i for i in ix('arm','fist','index','thumb') if 'collar' not in P.B[i]]].sum(1)
V=sharper(P.V,MF,14,{1:.7,2:1.2,3:1.4}[STAR]*(1-.92*np.clip(_h*1.5,0,1))*(1-.85*_hd));P.V=V;M0=Mover(P)
# ------------------------------------------------------------------ the snakes under him: how thick, and where each runs
LIFT={1:0.,2:.10,3:.21}[STAR]      # he is shaped at a man's height and stood up higher at the end: until then the ground lies this far below 0
HS={1:.44,2:.44,3:.53}[STAR];TR={1:.100,2:.178,3:.235}[STAR];r_leg={1:.088,2:.098,3:.128}[STAR]
NARROW=.86      # the coils keep close in under him
def line(pts,rad,outs,n=420):      # low points are given as height above lying flat; rad, outs: one a point
    pts=A_(pts)*[NARROW,1,NARROW];rad=A_(rad);Q=pts.copy();Q[:,1]=pts[:,1]+(rad-.012)*(1-smooth(pts[:,1],.05,.55))-LIFT*(1-smooth(pts[:,1],.10,.80));C=curve(Q,n);ixs=np.maximum.accumulate(cKDTree(C).query(Q)[1])+np.arange(len(Q))*1e-3;i=np.arange(n);R=np.interp(i,ixs,rad);O=n_(np.stack([np.interp(i,ixs,A_(outs,float)[:,k]) for k in range(3)],1));C[:,1]=np.maximum(C[:,1],R-.014-LIFT);return C,O,R
U_,B_,F0=(0,1,0),(0,0,-1),(0,0,1);UB=(0,1,-1)
T1,T2,T3_=TR*1.0,TR,TR
TRUNK={1:([[-1.06,.62,-.26],[-1.13,.42,-.28],[-1.08,.16,-.30],[-.86,.01,-.34],[-.55,.02,-.50],[-.25,.10,-.50],[-.12,.26,-.30],[-.30,.30,-.06],[-.62,.24,.00],[-.84,.10,.10],[-.76,.0,.34],[-.44,.0,.42],[-.20,.03,.25],[-.150,.26,.12],[-.145,.52,.055],[-.130,.74,.052]],
      [.012,.034,.060,.078,.092,.103,.112,.120,.127,.133,.140,.143,.130,.102,.082,.045],[UB]*3+[U_]*9+[UB,B_,B_,B_],(-87,0,0),(-.105,.93,.02)),
 2:([[-1.00,.98,-.52],[-1.14,.86,-.50],[-1.20,.60,-.50],[-1.10,.20,-.52],[-.84,.0,-.60],[-.48,.0,-.66],[-.20,.10,-.52],[-.24,.30,-.22],[-.56,.34,-.10],[-.92,.22,-.06],[-1.02,.05,.20],[-.76,.0,.46],[-.36,.0,.44],[-.08,.05,.24],[.0,.34,.05],[.0,.62,-.005],[.0,.86,-.02]],
      [.012,.034,.056,.080,.100,.115,.128,.140,.152,.160,.166,.172,.184,.196,.196,.184,.166],[UB]*3+[U_]*9+[UB,B_,B_,B_,B_],(-88,0,0),(0,1.02,-.03)),
 3:([[-.72,.96,-.74],[-.88,1.08,-.72],[-1.04,.98,-.70],[-1.06,.62,-.66],[-.98,.22,-.68],[-.74,.0,-.86],[-.34,.0,-.86],[-.16,.14,-.60],[-.38,.36,-.30],[-.80,.42,-.20],[-1.18,.26,-.10],[-1.26,.05,.24],[-.94,.0,.54],[-.44,.0,.52],[-.10,.05,.28],[.0,.36,.06],[.0,.64,.0],[.0,.82,-.02]],
      [.016,.044,.070,.095,.118,.136,.150,.164,.180,.194,.204,.212,.224,.240,.262,.262,.248,.190],[UB]*4+[U_]*9+[UB,B_,B_,B_,B_],(-88,0,0),(0,.98,-.03))}[STAR]
def vine(pre,pts,rad,outs,head,look,n,a=.45,b=.45,top='end'):
    C,O,R=line(pts,rad,outs);y=C[:,1];k=np.linspace(0,1,len(C));g=smooth(y,.30-LIFT,.80)*(smooth(k,.6,.8) if top=='end' else 1-smooth(k,.25,.5));v=Vine(pre,C,O,A_(head)*[1 if top=='end' else .90,1,1],look,n,g,a,b);kb=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))];Le=v.L
    v.R=lambda s_,Le=Le,kb=kb,R=R:np.interp(np.asarray(s_,float),np.r_[kb,Le],np.r_[R,R[-1]*(.97 if top!='end' else 1)]);return v
TV=vine('t',TRUNK[0],TRUNK[1],TRUNK[2],TRUNK[4],TRUNK[3],{1:10,2:10,3:10}[STAR],.4,.3)
L_=r_leg
HEADED={1:[('n0',[[.122,.93,.02],[.130,.74,.052],[.138,.50,.030],[.165,.22,-.05],[.27,.0,-.12],[.44,.0,-.04],[.57,.02,.06],[.60,.16,.10],[.56,.36,.05]],[.045,.082,.104,.116,.117,.113,.107,.099,.088],[B_,B_,B_,UB,U_,U_,(-.3,1,-.2),(-1,.3,-.4),(-1,.2,-.5)],(.70,.63,.16),(14,42,0))],
 2:[('n0',[[.04,.88,-.06],[.08,.60,-.10],[.16,.28,-.16],[.34,.0,-.12],[.58,.0,.02],[.74,.01,.18],[.80,.20,.20],[.74,.44,.12]],[.12,.12,.12,.115,.110,.104,.096,.086],[B_,B_,UB,U_,U_,(-.3,1,-.2),(-1,.3,-.5),(-1,.2,-.6)],(.90,.78,.26),(14,40,0)),
    ('n1',[[-.05,.86,-.10],[-.14,.52,-.24],[-.30,.12,-.36],[-.46,.0,-.34],[-.62,.12,-.34],[-.66,.42,-.36],[-.60,.66,-.38]],[.10]*3+[.098,.094,.088,.080],[B_,UB,U_,U_,(.3,1,-.3),(.3,.2,-1),(.2,.1,-1)],(-.66,.98,-.16),(16,-30,0)),
    ('n2',[[.06,.86,-.12],[.18,.50,-.28],[.32,.12,-.44],[.52,.0,-.46],[.68,.12,-.40],[.66,.46,-.40],[.58,.76,-.42]],[.10]*3+[.098,.094,.088,.080],[B_,UB,U_,U_,(-.3,1,-.3),(-.3,.2,-1),(-.2,.1,-1)],(.62,1.10,-.18),(16,24,0))],
 3:[('n0',[[.08,.88,-.06],[.16,.58,-.10],[.28,.26,-.14],[.50,.0,-.06],[.78,.0,.12],[.98,.02,.30],[1.06,.26,.32],[.98,.58,.22]],[.15,.15,.15,.148,.142,.134,.124,.110],[B_,B_,UB,U_,U_,(-.3,1,-.2),(-1,.3,-.5),(-1,.2,-.6)],(1.16,.98,.40),(14,38,0)),
    ('n1',[[-.05,.86,-.12],[-.18,.52,-.30],[-.36,.12,-.44],[-.54,.0,-.40],[-.70,.16,-.40],[-.74,.56,-.42],[-.66,.88,-.44]],[.13]*3+[.126,.120,.112,.102],[B_,UB,U_,U_,(.3,1,-.3),(.3,.2,-1),(.2,.1,-1)],(-.72,1.22,-.18),(16,-30,0)),
    ('n2',[[.08,.86,-.14],[.24,.50,-.34],[.44,.12,-.56],[.70,.0,-.58],[.92,.16,-.36],[.92,.62,-.22],[.84,.98,-.24]],[.13]*3+[.126,.120,.112,.102],[B_,UB,U_,U_,(-.3,1,-.3),(-.3,.2,-1),(-.2,.1,-1)],(.88,1.34,-.02),(16,24,0))]}[STAR]
NK=[vine(p,a,b,c,h,l,{1:8,2:7,3:7}[STAR],.55,.55,'start') for p,a,b,c,h,l in HEADED]
for v in [TV]+NK:v.J=J
TV.bones(P.B,P.UP,J);[n.bones(P.B,P.UP,J,[0,-.07*HS,-.05*HS]) for n in NK]
if STAR==3:P.add('beam','spine_03',v3(0,1.30,-.36)) if False else (P.B.append('beam'),P.UP.update(beam='spine_03'),J.update(beam=v3(-.06,1.30,-.46)))
B=P.B;PW=np.c_[P.W,np.zeros((len(P.W),len(B)-P.W.shape[1]))];P.W=PW;UQ=np.unique(MF);VQ,WQ=V[UQ],PW[UQ]      # only his own skin: MakeHuman's helper corners carry weights of their own
FG=Figure(f'bl{STAR}',B,J);SM=Smith(FG,B,1.3);W1=lambda n:FG.bone(n,1)[0];pick=lambda n,k:np.repeat(W1(n)[None],k,0);now(f'{len(B)} bones');stuffs(FG.tex,seed=31,tarnish={1:.6,2:.8,3:.7}[STAR],tag=FG.tag+'-')
# ------------------------------------------------------------------ colours
STONE=G_(182,167,140);OLIVE,DARK,BELLY={1:(STONE,STONE*.8,STONE),2:(G_(146,138,88),G_(74,76,48),G_(206,164,112)),3:(G_(140,126,84),G_(66,62,46),G_(184,146,104))}[STAR];BRONZE=G_(142,112,66)
def snaketone(V_,a,N_,k=1.):
    n=.7*NZ[0](V_,2.6)+.5*NZ[1](V_,7.);be=smooth(np.abs(a)/np.pi,.60,.82)[:,None];bk=(1-smooth(np.abs(a)/np.pi+.06*n,.08,.46))[:,None];c=OLIVE*(1-.72*bk)+DARK*.72*bk;c=c*(1-.16*smooth(n,-.1,1.2)[:,None]);c=c*(1-be)+BELLY*be*(1-.10*smooth(n,.0,1.)[:,None]);return np.clip(c*(.74+.28*smooth(V_[:,1],.0,.8)[:,None])*k,0,1.3)
def tone(K,a,I,y,x):c=A_([.80,.79,.77])*(.46+.64*smooth(y,.05,.9)[...,None])*(1+.12*I[...,:1])+(smooth(y,.62,.97)*(1-.4*x))[...,None]*A_([.20,.19,.16]);b=A_([.88,.86,.82])*(.46+.58*smooth(y,.1,.9)[...,None])*(1-.25*smooth(x,.6,1.)[...,None]);return np.where((K==2)[...,None],b,c)
if STAR>1:FG.tex['skin']=scales(FG.tag+'-skin',1024,1024,back={2:22,3:24}[STAR],rows=20,belly=.165,tone=tone,rough=(.38,.62),deep=1.4,keel=.45,scute=1.7);FG.tex['skin'].update(size=768,bumps={2:640,3:640}[STAR],shine=256);now('scales')
exec(open(os.path.join(HERE,{1:'belserpent_stone.py',2:'belserpent_man.py',3:'belserpent_man.py'}[STAR])).read())
# ------------------------------------------------------------------ the snakes' heads: a python's, broad and calm
def shapehead(sk,un):
    def skull(p):q=np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1);d=sk(p);return join(d,path(q,[(.070,.105,.44),(.140,.140,.27),(.185,.120,.08)],[.022,.030,.030]),.030)
    return skull,un
def headtone(p,n,d):
    if STAR==1:
        a,b,c,e=NZ[0](p,3.,3),NZ[1](p,9.,3),NZ[2](p,30.,2),NZ[3](p,90.);d['inside']=STONE*.42;k=smooth(np.abs(NZ[1](p+3,2.2)),.05,.0);return STONE*(1+.05*a+.05*b+.05*c+.05*e)[:,None]*(1-.35*k)[:,None]*(1-.2*smooth(b+.4*c,.6,1.6))[:,None]
    be=d['belly'][:,None];dk=smooth(p[:,1]+.05*d['n1'](p,6.),.04,.18)[:,None];c=OLIVE*(1-.70*dk)+DARK*.70*dk;c=c*(1-be)+BELLY*be;return c*(1-.45*d['stripe'][:,None])
VP=Viper(FG,{1:(3800,1500),2:(2100,850),3:(2100,850)}[STAR],headtone,squash=(.86,.84,1.04),mat='hide|head2' if False else 'hide|snakehead',name='snakehead',rough=(.55,.25) if STAR>1 else (.85,.1),n=768,size={1:512,2:512,3:512}[STAR],cell=(.020,.024),seam=.7 if STAR>1 else .13,carve=shapehead,label='bel',pack=.020);now('snake head')
FG.tex.setdefault('eye2',dict(rough=.12,metal=0));FG.tex['bone']=dict(rough=.4,metal=0)
for i,n in enumerate(NK):
    kw=dict(eye=tuple(STONE*.62),fangs=tuple(STONE),tongue=tuple(STONE*.8),slit=tuple(STONE*.5)) if STAR==1 else dict(eye=(.95,.70,.22))
    if STAR==1:FG.tex['eye']=dict(rough=.8,metal=0)
    k0=set(FG.p);e0=len(FG.p.get('silk|eye',[]));VP.place(J[n.pre+'head'],n.R0,HS*({0:1.,1:.86,2:.86}[i]),n.pre+'head',n.pre+'jaw',fine=160,big=.80,**kw)
    if STAR>1 and 'silk|eye' in FG.p:FG.p.setdefault('silk|eye2',[]).extend(FG.p['silk|eye'][e0:]);FG.p['silk|eye']=FG.p['silk|eye'][:e0]
    if 'silk|eye' in FG.p and not FG.p['silk|eye']:del FG.p['silk|eye']
if STAR==3:exec(open(os.path.join(HERE,'belserpent_load.py')).read())
# ------------------------------------------------------------------ only the bones he needs go out: no legs, fingers in two groups, and the statue has no arms to speak of
def gone(b):
    if b.startswith(('leg','toe')):return 'hips'
    if b=='jaw':return 'head'
    if STAR==1 and b.startswith(('arm','fist','index','thumb')) and 'collar' not in b and not b.endswith('_01'):return f'arm_{b.split("_")[1]}_01'
    if b.startswith('index'):return b.replace('index','fist')
    if b.startswith('thumb') and b.endswith('_3'):return b[:-1]+'2'
J.update({b:A_(J[b])+[0,LIFT,0] for b in B if b!='root'})
for k,l in FG.p.items():FG.p[k]=[(np.asarray(q[0])+[0,LIFT,0],*q[1:]) for q in l]
def up_(d):d['base']=d['base']+[0,LIFT,0];d['head']=d['head']+[0,LIFT,0];return d
full=dict(J={k:np.asarray(v,float) for k,v in J.items()},UP=dict(P.UP),B=list(B));keep=[b for b in B if not gone(b)];Mx=np.zeros((len(B),len(keep)))
for i,b in enumerate(B):
    c=b
    while gone(c):c=gone(c)
    Mx[i,keep.index(c)]=1
if not os.environ.get('QUICK'):settle(FG,skip=('eye','bone'),floor=.40);now('settled')
for k,l in FG.p.items():FG.p[k]=[(*q[:4],np.asarray(q[4])@Mx,q[5]) for q in l]
FG.B=keep;FG.J={b:J[b] for b in keep};[FG.tex[k].update(q=78,nq=72) for k in ('skin','snakehead','trunk','stoneskin','engraved','beam') if k in FG.tex];FG.out()
json.dump(dict(up=P.UP,order=keep),open(FG.tag+'-bones.json','w'));pickle.dump(dict(full=full,keep=keep,trunk=up_(TV.dump()),necks=[up_(n.dump()) for n in NK],rad=[v.R(v.S.t) for v in [TV]+NK],hands=M0.hand),open(FG.tag+'-line.pkl','wb'));now(f'done, {len(keep)} bones')
