# Kulullu, the fish-man, one of the eleven Tiamat makes in the Babylonian Epic of Creation: python kulullu.py STAR      (KEEP=1 keeps his painted skin, QUICK=1 leaves out the soft shading)
import bpy,sys,os,time,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from rags import *;from skin import skin
from carp import *
from move import Mover
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True);KEEP=int(os.environ.get('KEEP') or 0);v3=lambda *a:np.array(a,float);TAU=2*np.pi;N1,N2,N3=Noise(3),Noise(11),Noise(23)
FACE={'nose/nose-hump-incr':.35,'nose/nose-scale-vert-incr':.25,'nose/nose-scale-depth-incr':.40,'nose/nose-scale-horiz-incr':.25,'eyebrows/eyebrows-trans-down':.35,'eyebrows/eyebrows-trans-forward':.9,'eyebrows/eyebrows-angle-down':.6,'cheek/*-cheek-bones-incr':.6,'head/head-rectangular':.3,'head/head-age-incr':{1:.35,2:.45,3:.65}[STAR],'mouth/mouth-laugh-lines-in':.4,'chin/chin-width-incr':.4,'head/head-square':.4,'eyes/*-eye-height2-decr':.2,'mouth/mouth-angles-down':.3}
big={1:.72,2:.98,3:1.12}[STAR]
BODY={'torso/measure-shoulder-dist-incr':.7,'neck/neck-scale-horiz-incr':.8,'neck/neck-scale-depth-incr':.7,'torso/torso-vshape-incr':.55*big,'torso/torso-muscle-dorsi-incr':1.*big,'torso/torso-muscle-pectoral-incr':1.*big,'torso/torso-scale-depth-incr':.50*big,'arms/*-upperarm-shoulder-muscle-incr':1.*big,'arms/*-upperarm-muscle-incr':1.1*big,'torso/torso-scale-horiz-incr':.65*big,'arms/*-lowerarm-muscle-incr':.70*big,'stomach/stomach-tone-incr':.95}
fat={1:.85,2:1.2,3:1.35}[STAR]
P=Person(man({1:.36,2:.44,3:.52}[STAR],{1:.36,2:.40,3:.40}[STAR],(.86,.08,.06),FACE,BODY),head={1:1.29,2:1.27,3:1.30}[STAR],hand={1:1.42,2:1.48,3:1.52}[STAR],thick={k:v*fat for k,v in {'arm_*_01':.014,'arm_*_02':.008,'arm_*_twist':.010,'arm_*_collar':.012,'spine_03':.013,'spine_02':.010,'spine_01':.008,'neck_01':.016}.items()});J=P.J;S=P.S
F_=np.array(tris([[c[0] for c in q] for q in P.F['body']]));ix=lambda *k:[i for i,b in enumerate(P.B) if b.startswith(k)];_h=P.W[:,ix('fist','index','thumb','head','jaw')].sum(1);V=P.V+(P.V-eased(P.V,F_,14))*({1:1.3,2:1.25,3:1.45}[STAR]*(1-np.clip(_h*1.3,0,1)))[:,None];P.V=V
M0=Mover(P);LEG=[b for b in P.B if b.startswith(('leg','toe'))];LJ={b:(list(map(float,J[b])),P.UP[b]) for b in LEG}      # Mover still wants to know where legs would be
_k=[i for i,b in enumerate(P.B) if b not in LEG];P.W[:,P.B.index('hips')]+=P.W[:,ix('leg','toe')].sum(1);P.W=P.W[:,_k];P.B=[P.B[i] for i in _k]
for b in LEG:del J[b],P.UP[b]
# ------------------------------------------------------------------ colours
SK={1:G_(176,122,82),2:G_(98,118,108),3:G_(92,120,120)}[STAR];HAIR={1:G_(84,58,40),2:G_(78,58,46),3:G_(204,228,236)}[STAR];GOLD=G_(226,164,66);BRONZE=G_(120,88,60);CLAY={1:G_(166,98,64),2:G_(170,98,62)}.get(STAR)
def fish(i,I,a):      # a scale: where on the line, its own number, how it faces (belly 1, back -1)
    i=np.asarray(i,float);I=np.asarray(I,float);b=np.sin(a);t=(i/240)[:,None];be=smooth(b,-.1,.95)[:,None];ba=smooth(-b,.0,.95)[:,None];v=(.74+.44*I)[:,None];q=np.modf(I*7.31)[0][:,None]
    if STAR==1:c=G_(168,112,58)*(1-be)+G_(212,162,98)*be;c=c*(1-ba*.55)+G_(92,60,36)*ba*.55;c=c*(1-.18*t);c=np.where(q>.84,c*.6+G_(222,160,82)*.4,c)
    elif STAR==2:c=G_(48,122,120)*(1-be)+G_(132,156,124)*be;c=c*(1-ba*.6)+G_(26,70,80)*ba*.6;c=np.where(q>.80,c*.5+G_(70,176,160)*.5,np.where(q<.16,c*.6+G_(48,96,120)*.4,c));w=smooth(np.cos(a)*0+I,.86,1.)[:,None]*.5;c=c*(1-w)+G_(196,150,92)*w
    else:c=G_(222,164,70)*(1-be)+G_(246,212,138)*be;c=c*(1-ba*.5)+G_(150,96,34)*ba*.5;c=np.where(q>.86,c*.55+G_(255,226,150)*.45,np.where(q<.12,c*.6+G_(120,150,130)*.4,c))
    return np.clip(c*v,0,1)
# ------------------------------------------------------------------ the line of the fish
PTS,DEEP,WIDE={1:([(0,1.26,-.012),(0,1.10,-.005),(0,.86,.015),(0,.66,.050),(0,.44,.040),(-.01,.25,-.060),(-.05,.150,-.25),(-.13,.125,-.47),(-.24,.17,-.67),(-.33,.29,-.80),(-.37,.43,-.85)],[.150,.150,.180,.216,.218,.194,.160,.124,.092,.064,.044],[1.12,1.12,1.10,1.04,1.0,.98,.95,.92,.88,.84,.9]),
 2:([(0,1.26,-.012),(0,1.10,-.005),(0,.86,.015),(0,.66,.055),(0,.44,.050),(-.01,.26,-.060),(-.06,.165,-.27),(-.16,.140,-.51),(-.29,.20,-.72),(-.38,.35,-.84),(-.42,.52,-.87)],[.160,.160,.192,.230,.232,.208,.176,.138,.102,.072,.050],[1.12,1.12,1.10,1.05,1.0,.98,.95,.92,.88,.84,.9]),
 3:([(0,1.26,-.012),(0,1.10,-.005),(0,.85,.020),(0,.65,.070),(0,.45,.060),(-.02,.29,-.055),(-.08,.230,-.27),(-.18,.300,-.50),(-.29,.49,-.67),(-.36,.75,-.76),(-.38,1.00,-.78)],[.165,.165,.200,.240,.244,.220,.188,.152,.116,.084,.058],[1.12,1.12,1.10,1.05,1.0,.98,.95,.92,.88,.84,.9])}[STAR]
FT=[.04,.145,.24,.37,.49,.61,.72,.82,.92]      # where along it the tail's joints stand
FG=Figure(f'k{STAR}',P.B,P.J);tg=FG.tag+'-';SM=Smith(FG,P.B,1.4);R=Rags(FG,SM,P,V,F_,P.W,('hair','grain') if STAR==1 else ('hair',) if STAR==3 else ('hair','grain'))
waist=lambda y,a:R.girth(y,a)+.004
K=Carp(FG,PTS,DEEP,WIDE,20,241,waist,(.90,1.02),seed=STAR);_l=K.arc[-1];TJ=[K.at((.16+f*(_l-.16))/_l) for f in FT];TN=[f'tail_{i+1}' for i in range(len(FT))]
for k,(b,i) in enumerate(zip(TN,TJ)):P.add(b,'root' if k<5 else TN[k-1],K.L[i])
E,Te,Xe,De=K.L[-1],K.T[-1],K.X[-1],K.D[-1]
for s_,m in (('L',1),('R',-1)):P.add(f'fluke_{s_}',TN[-1],E+Xe*m*.03);P.add(f'hip_{s_}','tail_2',K.ring(TJ[1],np.array([.15 if m>0 else np.pi-.15]))[0]);P.add(f'bend_{s_}','tail_5',K.ring(TJ[4],np.array([-.1 if m>0 else np.pi+.1]))[0])
P.add('back_1','spine_01',v3(0,1.12,-.17));P.add('back_2','tail_3',K.ring(TJ[2],np.array([-np.pi/2]))[0])
BN={1:3,2:3,3:4}[STAR];LB={1:.29,2:.36,3:.56}[STAR];BC=[('beard_1','head')]+[(f'beard_{i}',f'beard_{i-1}') for i in range(2,BN+1)]
chin=P.hd([0,.722,.140]);_tb=bvh(V,F_);ctr=curve([chin+v3(0,.02,0),chin+v3(0,-.10,.040),chin+v3(0,-LB*.5,.055 if STAR<3 else .07),chin+v3(0,-LB,.045 if STAR<3 else .06)],80)
for _i,_p in enumerate(ctr):      # and it lies on his chest, not in it
    _h1=max([.6-q[3] for x in (-.09,-.05,0,.05,.09) for q in [_tb.ray_cast((x,_p[1],.6),(0,0,-1.),.6)] if q[0] is not None and _p[1]<J['neck_01'][1]-.02] or [0]);ctr[_i,2]=max(_p[2],_h1+{1:.012,2:.016,3:.030}[STAR])
ctr=nd.gaussian_filter1d(ctr,3,axis=0,mode='nearest')
for k,(b,u) in enumerate(BC):P.add(b,u,ctr[int((k+.15)/BN*79)])
if STAR<3:JAR=v3(.19,1.17,.32) if STAR==1 else v3(.25,1.10,.33);P.add('jar','root',JAR)
if STAR>1:exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'kulullu_water.py')).read().split('# ---- drawn')[0])      # the joints of his water
P.W=np.c_[P.W,np.zeros((len(P.W),len(P.B)-P.W.shape[1]))];FG.B=P.B;SM.B=P.B;R.W=P.W;K.joints(['hips']+TN[1:],np.r_[TJ[0]-1,TJ[1:]]);one=lambda n:FG.bone(n,1)[0]
_near=cKDTree(V[np.unique(F_)]);_nw=P.W[np.unique(F_)]
def skinw(X,k=6):d,i=_near.query(X,k=k);w=1/(d+.004)**2;return (_nw[i]*w[...,None]).sum(1)/w.sum(1)[:,None]
def top(X,W):k=smooth(X[:,1],.90,1.02)[:,None];return W*(1-k)+skinw(X)*k      # where fish becomes man it goes with the man's own skin
# ------------------------------------------------------------------ his skin; at two stars and three, scales come up over it
def hush(p):return smooth(p[...,1]*1.,.0,.01)
_pt=None
def scaly(name,p,n,c,h):      # scales painted on the skin, thinning out from the waist, the shoulders and the arms
    global _pt
    if name=='head' and STAR==1:return c,h
    sh=c.shape[:2];q=p.reshape(-1,3).astype(float);nn=n.reshape(-1,3).astype(float);y=q[:,1];x=np.abs(q[:,0]);w=.10*N1(q,5)+.05*N2(q,13);arm=smooth(x,.17,.26)
    want=smooth({1:1.02,2:1.10,3:1.06}[STAR]+{1:.13,2:.13,3:.13}[STAR]*smooth(-q[:,2],-.05,.12)+{1:.03,2:.08,3:.06}[STAR]*smooth(x,.05,.16)-y+w*{1:.4,2:1,3:1}[STAR],-.02,.12)*(1-arm)      # up from the waist, higher at the sides and back
    if STAR>1:out=smooth(nn[:,1]*.5+np.sign(q[:,0])*nn[:,0]*.35-nn[:,2]*.55+w*2.2,-.10,.55);want=np.maximum(want,np.maximum(arm*out,smooth(-nn[:,2]+w*2,.1,.6)*(1-arm))*(1. if STAR==2 else .85)*smooth(P.J['neck_01'][1]+.06-y+w*.4,-.01,.05)*(1-smooth(x,.62,.70)))
    if name=='head':want*=(1-smooth(y,J['neck_01'][1]+.02,J['neck_01'][1]+.08))
    on=np.where(want>.04)[0]
    if not len(on):return c,h
    if _pt is None:
        z=np.ones(len(V));a,_,_=scatter(V,F_,smooth(V[:,1],.9,.95),.027 if STAR>1 else .035,3);nr=cKDTree(V[np.unique(F_)]).query(a)[1];no=normals(V,F_)[np.unique(F_)][nr];wd=np.array([0,-1.,0])+0*a;m=np.sign(a[:,0]);ar=smooth(np.abs(a[:,0]),.20,.30)[:,None]
        ad=np.array([n_(J['arm_L_03']-J['arm_L_01'])*[s,1,1] for s in m]);d=n_(wd*(1-ar)+ad*ar);d=n_(d-no*(d*no).sum(1,keepdims=True));_pt=(cKDTree(a),a,d,np.cross(d,no),np.random.default_rng(4).random(len(a)))
    T,a,d,la,I=_pt;z_=.040 if STAR>1 else .052;b=q[on];D,i=T.query(b,k=9,workers=4);v=b[:,None]-a[i];t=(v*d[i]).sum(-1)/z_+.42;s=(v*la[i]).sum(-1)/(z_*.54);inn=(t>0)&(t<.45+.5*np.sqrt(np.clip(1-np.abs(s)**2.2,0,1)))&(np.abs(s)<1);tt=np.where(inn,t,-1);j=tt.argmax(1);r_=np.arange(len(on));ok=tt[r_,j]>0;t,s,I_=t[r_,j],s[r_,j],I[i[r_,j]];ed=.45+.5*np.sqrt(np.clip(1-np.abs(s)**2.2,0,1))-t
    k=smooth(want[on]*(.72+.55*I_),.30,.52)*ok;C=c.reshape(-1,3);H=h.reshape(-1);tone=fish(np.full(len(on),10.),I_,np.where(nn[on][:,2]>0,.6,-.9))*(1.05 if STAR!=3 else 1.);
    if STAR==1:tone=tone*.92
    if STAR==3:tone=tone*.30+SK*(.70+.5*I_)[:,None]*.70
    sc=tone*(.50+.62*np.clip(t*1.2,0,1))[:,None]*(1+.35*np.exp(-(ed/.05)**2))[:,None]*(1-.10*(np.cos(s*16)*.5+.5))[:,None];al=(k*{1:.86,2:.90,3:.80}[STAR])[:,None];C[on]=C[on]*(1-al)+np.clip(sc,0,1)*al;H[on]=H[on]*(1-k*.6)+k*(.0026*t+.0008*np.exp(-(ed/.05)**2));return C.reshape(*sh,3),H.reshape(sh)
def more(name,p,n,c,h):
    if STAR>1:      # a wet sheen of other colours under the skin
        q=p.astype(float);a=smooth(N1(q,4.)+.4*N2(q,11.),-.6,1.)[...,None];b=smooth(-n[...,1],-.2,.7)[...,None];o=G_(66,98,104) if STAR==2 else G_(76,112,120);r_=G_(160,130,96) if STAR==2 else G_(180,146,104);c=c*(1-.34*a)+o*c.mean(-1,keepdims=True)*2.2*.34*a;u=smooth(N3(q,3.)+.3*N2(q,16),.1,1.3)[...,None]*.42;c=c*(1-u)+r_*c.mean(-1,keepdims=True)*2.*u
        if name=='head':q_=(q-J['head'])/P.head;lip=0
    return scaly(name,p,n,c,h)
HID=(V[:,1]<.94)&(np.abs(V[:,0])<.30)
_a=np.arctan2(V[:,2]+.005,V[:,0])%TAU;_in=smooth({1:1.035,2:1.03,3:1.00}[STAR]+{1:.13,2:.19,3:.13}[STAR]*smooth(-np.sin(_a),-.75,.55)-.105-V[:,1],0,.06)*(np.abs(V[:,0])<.30);V=V.copy();V[:,[0,2]]*=(1-.22*_in)[:,None];P.V=V
L=dict(skin=SK,hair={1:HAIR,2:SK*.45,3:SK*.8}[STAR],age={1:.45,2:.7,3:1.}[STAR],dust={1:.05,2:0,3:0}[STAR],dusty=G_(120,88,60),stubble={1:.9,2:.5,3:.2}[STAR],iris={1:G_(104,68,38),2:G_(190,160,80),3:G_(220,196,120)}[STAR],more=more)
_c=f'/tmp/kulullu-skin{STAR}.pkl'
if KEEP and os.path.exists(_c):a,b,P.eye=pickle.load(open(_c,'rb'));FG.p={k:[(q[0],q[1],q[2],q[3],np.c_[q[4],np.zeros((len(q[4]),max(0,len(P.B)-q[4].shape[1])))][:,:len(P.B)],q[5]) for q in l] for k,l in a.items()};FG.tex.update(b)
else:t0=dict(FG.tex);skin(P,FG,FG.tag,L,hide=HID,sizes=(1024,2048),out=(448,896),seed=STAR);pickle.dump((FG.p,{k:v for k,v in FG.tex.items() if k not in t0},P.eye),open(_c,'wb'))
now('skin')
for l in FG.p.values():      # the courts are lit from above and behind: his face carries a little light of its own
    for i,q in enumerate(l):c=np.broadcast_to(np.asarray(q[5],float),(len(q[0]),3));k=smooth(q[0][:,1],P.hd([0,.70,.1])[1],P.hd([0,.76,.1])[1])*smooth(q[0][:,2],.0,.10);l[i]=(*q[:5],c*(1+{1:.60,2:.55,3:.45}[STAR]*k)[:,None])
# ------------------------------------------------------------------ the fish
pic_scales(FG.tag,FG.tex,{1:.46,2:.36,3:.38}[STAR],{1:.05,2:.15,3:.35}[STAR],512)
FIN={1:(G_(150,102,60),G_(92,62,40),G_(196,146,90)),2:(G_(60,122,126),G_(24,66,84),G_(178,134,88)),3:(G_(228,160,58),G_(150,92,30),G_(255,214,120))}[STAR];pic_fins(FG.tag,FG.tex,*FIN,rough={1:.55,2:.42,3:.38}[STAR],metal={1:0,2:0,3:.25}[STAR],size=768,torn={1:1.25,2:1.,3:.7}[STAR])
K.sleeve(fish,top=top,step=4,sides=28,start=K.up(.95))
rg=np.random.default_rng(8+STAR).random(20);EDGE=lambda a:{1:1.035,2:1.03,3:1.00}[STAR]+{1:.13,2:.19,3:.13}[STAR]*smooth(-np.sin(a),-.75,.55)      # how high the scales climb: low on his belly, up over the flanks and the small of his back
_ry=np.array([K.L[int(i)][1] for i in K.rows(0)]);ragged=lambda a:int((_ry>EDGE(a)-.075*rg[int(a/TAU*20+.5)%20]).sum())
K.scales(fish,0,ragged,top=top,cols=4);now('scales')
RAY=FIN[2]*.92;sz={1:1.,2:1.22,3:1.85}[STAR];SP={1:.0055,2:.0068,3:.0095}[STAR]
def fluke():
    for s_,m in (('L',1),('R',-1)):      # two lobes, one longer, spread across him so they are seen from the front and the back
        X=n_(Xe*.93+De*.36);Lg=(.46 if m<0 else .38)*{1:1.,2:1.15,3:1.62}[STAR];g=K.G[-1];b=[E+X*m*g*.10-Te*.05,E+X*m*g*.75-Te*.055,E+X*m*g*1.05-Te*.095];tip=[E+Te*Lg*.40-X*m*Lg*.02,E+Te*Lg*.62+X*m*Lg*.20,E+Te*Lg*.98+X*m*Lg*.44,E+Te*Lg*1.12+X*m*Lg*.74,E+Te*Lg*.74+X*m*Lg*.92,E+Te*Lg*.26+X*m*Lg*.80,E-Te*Lg*.04+X*m*Lg*.44]
        K.sail(b,tip,one(TN[-1]),one(f'fluke_{s_}'),np.cross(X,Te),0 if m>0 else 1,bow=.10*m*0+.07,rows=9,cols=17,spines=7,thick=SP*1.15,ray=RAY,curl=-.06)
fluke()
def side(b,i,a0,a1,dn,L,W0,cell,sp=5,sweep=.5,cur=.0,lift=.55,stp=.035):      # a paired fin: rooted along the line, fanned out and down
    for s_,m in (('L',1),('R',-1)):
        f=lambda a:a if m>0 else np.pi-a;r0=[K.ring(i+q*stp*241,np.array([f(a0+(a1-a0)*q)]),-.012)[0] for q in (0,.5,1)];o=K.out(i,np.array([f(a0)]))[0];T=K.T[i];side_=n_(o*[1,.3,1]);d=n_(T*(1-lift)+side_*lift);bk=-K.D[i]
        tip=[r0[0]+n_(d+T*.0+side_*.35)*L*.62,r0[0]+n_(d*1.+bk*sweep*.35)*L*.98,r0[1]+n_(d*.8+T*.35+bk*sweep)*L*.96,r0[2]+n_(d*.45+T*.75+bk*sweep*1.1)*L*.66];K.sail(r0,tip,K.w([i]),one(f'{b}_{s_}'),K.D[i]*.8+o*.5,cell,bow=.10,rows=8,cols=11,spines=sp,thick=SP*.9,ray=RAY,curl=cur)
side('hip',TJ[1]+4,.10,.02,0,.27*sz,0,0,lift=.42,sweep=.55);side('bend',TJ[4]-4,.30,.15,0,.21*sz,0,1,lift=.60,sweep=.35)
# the fin down his back, tall between the shoulders and the hips, and a smaller one behind the bend
yy=np.linspace({1:1.24,2:1.32,3:1.36}[STAR],.98,9);zz=-(R.girth(yy,np.full(9,np.pi))+.005);b1=np.c_[0*yy,yy,zz+.012];i2=np.linspace(K.up(.95),TJ[3]-8,10);b2=np.array([K.ring(i,np.array([-np.pi/2]),-.012)[0] for i in i2]);B1=np.vstack([b1,b2]);u=np.linspace(0,1,len(B1));H=np.interp(u,[0,.12,.32,.55,.8,1],[.012,.17,.28,.23,.14,.04])*sz;saw=1+.10*np.sin(u*TAU*4.5);t1=B1+np.c_[-.62*H+.20*H*np.sin(u*TAU*2.2),-.16*H-.10*H*u,-H*saw];w0=np.vstack([skinw(b1),top(b2,K.w(i2))]);w1=np.where(u[:,None]<.55,one('back_1'),one('back_2'));kk=smooth(u,.35,.70)[:,None];w1=one('back_1')*(1-kk)+one('back_2')*kk
K.sail(B1,t1,w0,w1,v3(1,0,0),1,bow=.12,rows=7,cols=19,spines=10,thick=SP,ray=RAY,wave=.05,tone=1.25)
i3=np.linspace(TJ[5]-6,TJ[7]-6,8);b3=np.array([K.ring(i,np.array([-np.pi/2]),-.010)[0] for i in i3]);o3=np.array([-K.D[int(i)]+K.T[int(i)]*.7 for i in i3]);h3=np.interp(np.linspace(0,1,8),[0,.3,1],[.05,.11,.03])*sz;K.sail(b3,b3+n_(o3)*h3[:,None],K.w(i3),K.w(i3+6),Xe,0,rows=5,cols=9,spines=5,thick=SP*.8,ray=RAY)
now('fins')
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'kulullu_head.py')).read())
if STAR<3:exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'kulullu_jar.py')).read())
if STAR>1:exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'kulullu_water.py')).read().split('# ---- drawn')[1])
if not os.environ.get('QUICK'):settle(FG,skip=('silk|eye','silk|water','silk|river','hide|head','hide|trunk'))
FG.out();json.dump(dict(up=P.UP,order=P.B,legs=LJ,girth=[float(K.G[i]) for i in TJ],hands={k:{a:list(map(float,b)) for a,b in v.items()} for k,v in M0.hand.items()}),open(FG.tag+'-bones.json','w'));now('done')
