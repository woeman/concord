# The Watcher at the King's Gate, carved at Hattusa in the 14th or 13th century BC: python3 watcher.py STAR [body]
import bpy,sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from person import *;from skin import *
import time;STAR=int(sys.argv[1]);rng=np.random.default_rng(STAR)
FACE={'nose/nose-hump-incr':.35,'nose/nose-scale-vert-incr':.35,'nose/nose-scale-depth-incr':.35,'nose/nose-width1-incr':.15,'eyebrows/eyebrows-trans-down':.35,'eyebrows/eyebrows-trans-forward':.75,'eyebrows/eyebrows-angle-down':.5,'cheek/*-cheek-bones-incr':.55,'head/head-rectangular':.35,'head/head-age-incr':.30,'mouth/mouth-laugh-lines-in':.45,'cheek/*-cheek-volume-decr':.35,'chin/chin-width-incr':.65,'chin/chin-prominent-incr':.55,'chin/chin-height-incr':.3,'chin/chin-cleft-incr':.4,'head/head-square':.45,'eyes/*-eye-eyefold-down':.12,'eyes/*-eye-scale-incr':.10,'eyes/*-eye-height2-decr':.25,'mouth/mouth-angles-down':.25,'mouth/mouth-scale-horiz-incr':.25,'mouth/mouth-lowerlip-volume-incr':.3}
BODY={'torso/measure-shoulder-dist-incr':.55,'neck/neck-scale-horiz-incr':.75,'neck/neck-scale-depth-incr':.6,'torso/torso-vshape-incr':.75,'torso/torso-muscle-dorsi-incr':.8,'torso/torso-muscle-pectoral-incr':.8,'torso/torso-scale-depth-incr':.3,'arms/*-upperarm-shoulder-muscle-incr':.85,'arms/*-upperarm-muscle-incr':1.,'torso/torso-scale-horiz-incr':.55,'arms/*-lowerarm-muscle-incr':.8,'legs/*-lowerleg-muscle-incr':1.,'legs/*-upperleg-muscle-incr':.8,'legs/*-lowerleg-scale-horiz-incr':.35,'legs/*-upperleg-scale-horiz-incr':.3,'stomach/stomach-tone-incr':.9}
P=Person(man(.30,.34,(.8,.2,0),FACE,BODY),head=1.26,hand=1.38,foot=1.22,thick={'arm_*_01':.014,'arm_*_02':.016,'arm_*_twist':.014,'arm_*_collar':.010,'leg_*_01':.016,'leg_*_02':.018,'spine_03':.010,'spine_02':.008,'spine_01':.006,'neck_01':.014})
from gear import *
def crust(s):   # his left side came out of the wall last: shoulder and arm, shin and foot
    x,y=s[...,0],s[...,1];arm=smooth(x,.13,.20)*smooth(y,-.2,0)*(.95-.25*smooth(x,.30,.42));leg=smooth(x,.02,.05)*smooth(-y,.36,.50)*smooth(1-y*0,0,1);return np.maximum(arm*.80,leg)
SUN=G_(160,102,66);L={1:dict(skin=SUN,hair=G_(34,25,21),age=.30,dust=.0,stubble=.95,crust=crust),2:dict(skin=SUN,hair=G_(34,25,21),age=.32,dust=.05,stubble=1.),3:dict(skin=SUN*.97,hair=G_(34,25,21),age=.36,dust=.0,stubble=1.)}[STAR]
METAL={1:G_(158,106,54),2:G_(168,113,54),3:G_(190,130,58)}[STAR];DARK={1:G_(106,68,36),2:G_(110,70,36),3:G_(124,80,38)}[STAR];CREAM=G_(206,174,124);RED=G_(134,22,20);LEATHER=G_(84,54,36);HAIR=G_(34,24,19);CORD=G_(255,214,150);IVORY=G_(236,214,168)
# ------------------------------------------------------------------ joints for what he carries and what hangs from him
V=P.V;J=P.J;from move import Mover
M0=Mover(P);HR,HL=M0.hand['R'],M0.hand['L'];P.add('axe','arm_R_03',HR['at']);P.add('sword','arm_L_03',HL['at'])
body=Surface(V,np.array(tri_([[c[0] for c in q] for q in P.F['body']])),P.W);ARM=P.W[:,[P.B.index(b) for b in P.B if b.startswith(('arm','fist','index','thumb')) and 'collar' not in b]].sum(1);TORSO=bvh(V,body.F[(ARM[body.F].max(1)<.35)&(V[body.F][:,:,1].max(1)>.70)])
def girth(y,a,tree=None,cz=-.005,far=.6):   # how far out the body reaches at height y, looking along angle a (0 is forwards)
    o=[];a=np.atleast_1d(a);y=np.broadcast_to(y,a.shape)
    for q,h in zip(a,y):
        d=np.array([np.sin(q),0,np.cos(q)]);t=(tree or TORSO).ray_cast(tuple(np.array([0,h,cz])+d*far),tuple(-d),far);o.append(far-t[3] if t[0] is not None else np.nan)
    o=np.array(o);b=np.isnan(o);
    if b.any() and not b.all():o[b]=np.interp(np.where(b)[0],np.where(~b)[0],o[~b])
    return o
BELT=1.045;NK=10;KA=np.arange(NK)/NK*2*np.pi;HEM={1:.60,2:.58,3:.56}[STAR];TOPK=1.0
kr=girth(TOPK,KA)+.02
for i,a in enumerate(KA):
    d=np.array([np.sin(a),0,np.cos(a)]);p=lambda y,o:np.array([0,y,-.005])+d*(kr[i]+o);P.add(f'kilt_{i}_1','hips',p(TOPK-.012,0));P.add(f'kilt_{i}_2',f'kilt_{i}_1',p((TOPK+HEM)/2,.035))
P.add('hair_1','head',P.hd([0,.72,-.045]));P.add('hair_2','hair_1',J['hair_1']+[0,-.10,-.035]);P.add('hair_3','hair_2',J['hair_2']+[0,-.10,-.01])
P.add('guard_1','head',P.hd([0,.80,-.075]));P.add('guard_2','guard_1',J['guard_1']+[0,-.15,-.045]);P.add('guard_3','guard_2',J['guard_2']+[0,-.17,-.015])
axf=HR['f'];axg=HR['g'];axp=np.cross(axg,axf);SH={1:.30,2:.30,3:.38}[STAR]   # shaft above the hand
P.add('tassel_1','axe',HR['at']-axg*.13);P.add('tassel_2','tassel_1',J['tassel_1']+[0,-.09,0])
if STAR>1:
    for i in range(4):
        x=[.17,.06,-.06,-.17][i];z=-.13-.03*(1-abs(x)/.2)
        for k in range(4):P.add(f'cloak_{i}_{k+1}','spine_03' if k==0 else f'cloak_{i}_{k}',[x*(1+.10*k),1.40-.30*k,z-.035*k-.02])
    PL=bez(*[[P.hd([0,y,z]) for y,z in ((1.055,.035),(1.17,.02),(1.19,-.085),(1.10,-.165),(.93,-.190),(.70,-.205),(.56,-.215))] if STAR==2 else [P.hd([0,y,z]) for y,z in ((1.225,.045),(1.335,.03),(1.35,-.09),(1.24,-.185),(1.02,-.225),(.74,-.245),(.50,-.255))]],40)
    P.add('crest_1','head',PL[3]);P.add('crest_2','crest_1',PL[15]);P.add('crest_3','crest_2',PL[26])
if STAR>2:P.add('gate','spine_03',[0,1.36,-.16])
FG=Figure(f'w{STAR}',P.B,P.J);SM=Smith(FG,P.B,1.4);stuffs(FG.tex,tarnish={1:1.,2:.8,3:.55}[STAR],tag=FG.tag+'-');W1=lambda n:FG.bone(n,1)[0];pick=lambda n,k:np.repeat(W1(n)[None],k,0);T_=time.time()
import pickle;_c=f'/tmp/skin{STAR}.pkl'
if os.environ.get('KEEP') and os.path.exists(_c):FG.p,_t,P.eye=pickle.load(open(_c,'rb'));FG.tex.update(_t)
else:
    HID=None if STAR==1 else (V[:,1]>(.97 if STAR==2 else .80))&(V[:,1]<1.38)&(ARM<(.06 if STAR==2 else .25))      # nobody sees the skin under armour
    skin(P,FG,FG.tag,L,hide=HID,sizes=(1536,2048),out=(576,768));pickle.dump((FG.p,FG.tex,P.eye),open(_c,'wb'))
print('skin',round(time.time()-T_),flush=True)
body=Surface(V,body.F,P.W,still=P.S)
# ------------------------------------------------------------------ helmet: a bronze cone fitted to his own head, with cheek flaps cut from the shape of his cheeks
HEADT=bvh(V,body.F[(P.S[body.F][:,:,1].min(1)>.66)&(np.abs(P.S[body.F][:,:,0]).max(1)<.082)]);ey=P.eye[1];h0=lambda y:P.hd([0,y,.045])
def helmet(top,point,off=.009,nA=72,nV=26,rnd=None,band=5):
    A=np.linspace(-np.pi,np.pi,nA+1);b=np.abs(A);rim=np.interp(b,[0,.45,.9,1.25,1.7,2.3,np.pi],[ey+.030,ey+.026,ey+.020,ey+.004,ey-.018,ey-.036,ey-.042]);G=[];crown=.905
    for t in np.linspace(0,1,nV):
        row=[]
        for a,r0 in zip(A,rim):
            y=r0+(top-r0)*t;d=np.array([np.sin(a),0,np.cos(a)]);f=.3;yy=min(y,crown-.01);h=HEADT.ray_cast(tuple(h0(yy)+d*f),tuple(-d),f);r=(f-h[3])/P.head if h[0] is not None else .0
            base=np.hypot(.076*np.sin(a),.098*np.cos(a))*1.0;k=np.clip((y-(ey+.035))/(top-ey-.035),0,1);cone=(base*1.04+off)*(1-k**point)**(rnd or (1/ (1.15 if point<2 else 1.0)));row.append(max(cone,(r+off)*(1-smooth(k,.25,.6))))
        G.append(row)
    G=nd.gaussian_filter(np.array(G),(1.0,1.0),mode=('nearest','wrap'));G[-1]=0;P_=np.array([[P.hd([np.sin(a)*G[i,j],r0+(top-r0)*t,.045+np.cos(a)*G[i,j]]) for j,(a,r0) in enumerate(zip(A,rim))] for i,t in enumerate(np.linspace(0,1,nV))]);m=nA+1
    F=np.array([q for i in range(nV-1) for j in range(nA) for q in ((i*m+j,i*m+j+1,(i+1)*m+j),(i*m+j+1,(i+1)*m+j+1,(i+1)*m+j))]);X=P_.reshape(-1,3);N=normals(X,F)
    if (N*(X-h0(ey+.04))).sum()<0:F=F[:,::-1];N=-N
    for i in range(nV):N[i*m]=N[i*m+nA]=n_(N[i*m]+N[i*m+nA])
    N[-m:]=[0,1,0];t=np.repeat(np.linspace(0,1,nV),m);c=METAL*(.72+.28*smooth(t,0,.25))[:,None];FG.put('metal|metal',X,F,np.c_[np.tile(A,nV)*.35,X[:,1]*5],'head',c,N)
    Nr=N.reshape(nV,m,3);bd=P_[:band+1]+Nr[:band+1]*.0055;k=band+1;Fb=np.array([q for i in range(k-1) for j in range(nA) for q in ((i*m+j,i*m+j+1,(i+1)*m+j),(i*m+j+1,(i+1)*m+j+1,(i+1)*m+j))]);Xb=bd.reshape(-1,3);nb_=normals(Xb,Fb)
    if (nb_*Nr[:k].reshape(-1,3)).sum()<0:Fb=Fb[:,::-1];nb_=-nb_
    FG.put('metal|engraved',Xb,Fb,np.c_[np.tile(A,k)*.6,Xb[:,1]*6],'head',METAL,nb_)      # the engraved band round his brow
    for i,r_ in ((0,.0062),(band,.0048)):SM.bead(bd[i],r_,'metal|metal',METAL,pick('head',m),9,True)
    for sg in (0,1) if STAR==1 else ():SM.bead(P_[band:-1,[36,0][sg]]+Nr[band:-1,[36,0][sg]]*.001,.0042,'metal|metal',METAL,pick('head',nV-1-band),7,False)
    # the neck guard: a plate that flares out behind him
    ix=np.r_[np.where(A>1.78)[0][:-1],np.where(A<-1.78)[0]];q=np.linspace(-1,1,len(ix));G_r=[]
    for t in np.linspace(0,1,7):
        o_=np.c_[np.sin(A[ix]),0*q,np.cos(A[ix])];G_r.append(P_[0][ix]+o_*(.004+.050*t**1.5)-np.array([0,1.,0])*((.110-.030*np.abs(q)**4)*t)[:,None])
    G_r=np.array(G_r);nu=len(ix);Fg=np.array([a for i in range(6) for j in range(nu-1) for a in ((i*nu+j,i*nu+j+1,i*nu+nu+j),(i*nu+j+1,i*nu+nu+j+1,i*nu+nu+j))]);Xg=G_r.reshape(-1,3);ng=normals(Xg,Fg);out_=np.tile(np.c_[np.sin(A[ix]),0*q,np.cos(A[ix])],(7,1))
    if (ng*out_).sum()<0:Fg=Fg[:,::-1];ng=-ng
    ug=np.c_[np.tile(q,7)*1.1,Xg[:,1]*6];FG.put('metal|engraved',Xg,Fg,ug,'head',METAL*.95,ng);FG.put('metal|metal',Xg-ng*.004,Fg[:,::-1],ug,'head',DARK,-ng);SM.bead(np.vstack([G_r[:,0],G_r[-1],G_r[::-1,-1]]),.0048,'metal|metal',METAL,pick('head',14+nu),8,False)
    return P_,A
def cheek(off,low,wide):   # a flap down each side: cut from the head itself
    Q0=body.part((P.S[:,1]>.69)&(np.abs(P.S[:,0])<.095)&(np.abs(P.S[:,0])>.012)&(P.S[:,2]>-.02))
    for sg in (1,-1):
        Q=Q0.part(Q0.m['still'][:,0]*sg>.010);s=Q.m['still'];y,z=s[:,1],s[:,2];v=np.clip((ey+.03-y)/(ey+.03-low),-.2,1.3);zc=np.interp(v,[0,.35,.75,1],[.068,.072,.088,.099]);hw=wide*np.interp(v,[-.2,0,.45,.85,1.0,1.02],[1,1,.92,.90,.72,0]);f=np.minimum(hw-np.abs(z-zc),(y-low)*1.2);f=np.minimum(f,(ey+.020-y))
        ear=np.exp(-((y-.80)/.03)**2-((z-.047)/.022)**2);C=Q.cut(f);C.eased(4,.6);SM.shell(C,'metal|engraved',METAL,off,.005,6.,rim=.0042,rimtone=METAL,W='head')
def horn(pts,r0,tone=IVORY,mat='silk|horn',n=30,rings=True,tip=None,raw=False):
    pts=[p if raw else P.hd(p) for p in pts];from scipy.interpolate import CubicSpline as CS;pts=np.array(pts);k=tidy(pts);C=CS(k/k[-1],pts)(np.linspace(0,1,n));t=np.linspace(0,1,n);r0=r0*1.22;R=r0*P.head*(1-t**1.5)**.9+.0012;ti=G_(92,66,44) if tip is None else tip;X,_=SM.tube(C,R,mat,'head',lambda u:tone*(1-smooth(u,.62,1.)[:,None]*.75)+ti*smooth(u,.62,1.)[:,None]*.75,14,uv=(1,1));SM.lathe(np.array([(-.004,r0*1.02),(-.002,r0*1.36),(.006,r0*1.42),(.013,r0*1.32),(.016,r0*1.0)])*P.head,C[0],C[2]-C[0],'metal|metal','head',METAL,18)
BRZ=dict(tone=METAL*1.03,tip=METAL*1.25,mat='metal|metal')
def finial(y0,prof):SM.lathe([(a,r) for a,r in prof],P.hd([0,y0,.045]),[0,1,0],'metal|metal','head',METAL,20)
if STAR==1:    # a round cap of a helmet with one great horn at the brow
    HM,HA=helmet(1.000,2.1,rnd=.56);cheek(.0085,.722,.031);horn([(-.022,ey+.055,.132),(-.032,ey+.066,.190),(-.040,ey+.112,.246),(-.042,ey+.190,.274),(-.038,ey+.275,.262),(-.030,ey+.345,.222)],.0245,**BRZ)
    finial(.998,[(-.012,.017),(.002,.015),(.007,.009),(.012,.012),(.019,.0105),(.026,.005),(.029,0)])
if STAR==2:    # two horns like a bull's, and a tall finial that holds a crest of red horsehair
    HM,HA=helmet(1.005,2.1,rnd=.56);cheek(.0085,.718,.032)
    for q in (1,-1):horn([(q*.060,ey+.070,.098),(q*.105,ey+.068,.118),(q*.148,ey+.100,.130),(q*.168,ey+.165,.132),(q*.160,ey+.235,.120),(q*.138,ey+.295,.100)],.0225,**BRZ)
    finial(1.002,[(-.015,.026),(.0,.024),(.006,.018),(.012,.021),(.020,.020),(.026,.014),(.050,.0125),(.055,.017),(.063,.016),(.068,.011),(.092,.0095),(.097,.013),(.104,.012),(.110,.005),(.135,.0022),(.150,0)])
if STAR==3:    # the helmet of a great god: a tall cone in stages, three pairs of horns one above another
    HM,HA=helmet(1.215,1.12,rnd=1.0,nV=34,band=5);cheek(.0085,.712,.033)
    for i in (12,19,26):SM.bead(HM[i]*1.0+n_(HM[i]-HM[i].mean(0))*.002,.0044,'metal|metal',METAL,pick('head',73),7,True)
    for i,ln_,r_ in ((8,.112,.0165),(15,.090,.0145),(22,.070,.0125)):
        for q,a_ in ((1,54),(-1,18)):
            b0=HM[i,a_]*.6+HM[i,a_-6 if q>0 else a_+6]*.4;o=np.array([q,0,.18]);horn([b0-o*.006,b0+o*ln_*.35+[0,-.004,0],b0+o*ln_*.75+[0,ln_*.12,0],b0+o*ln_*1.0+[0,ln_*.42,0],b0+o*ln_*1.02+[0,ln_*.85,0]],r_,raw=True,n=18,**BRZ)
    finial(1.205,[(-.020,.017),(.0,.015),(.004,.020),(.012,.020),(.017,.014),(.026,.013),(.030,.0)])
# ------------------------------------------------------------------ hair: long dark locks from under the neck guard
def between_bones(p,names,y=None):   # weights for something hanging down a chain, by how far along it lies
    B_=[J[n] for n in names];ax=n_(B_[-1]-B_[0]);h=(np.asarray(p)-B_[0])@ax;k=[(b-B_[0])@ax for b in B_]+[((B_[-1]-B_[0])@ax)*1.5];W=np.zeros((len(p),len(P.B)))
    for i,n in enumerate(names):
        c=(k[i]+k[i+1])/2;pc=(k[i-1]+k[i])/2 if i else -9;w=np.clip((h-(pc-.03))/.06,0,1) if i else np.ones(len(h));nx=np.clip((h-(c-.03)*1)/.06,0,1) if i<len(names)-1 else 0;W[:,P.B.index(n)]=w*(1-nx)
    return W/np.maximum(W.sum(1,keepdims=True),1e-6)
def locks(n,length,seed=1):
    r=np.random.default_rng(seed);nk=bvh(V,body.F)
    for i in range(n):
        a=np.pi+(i+.5-n/2)/n*3.5+r.normal()*.05;lay=i%3;y=ey-.03-.012*lay-.006*r.random();d=np.array([np.sin(a),0,np.cos(a)]);h=HEADT.ray_cast(tuple(P.hd([0,y,.045])+d*.3),tuple(-d),.3)
        if h[0] is None:continue
        p=np.array(h[0])+d*(.002+.007*lay);out=[p-[0,-.02,0]-d*.004];ln=length*(1-.26*abs(np.sin(a))**1.5)*r.uniform(.86,1.08);v=n_(d*.35+np.array([0,-1,0]));ph=r.uniform(0,6.28);m=15
        for k in range(m):
            v=n_(v*.72+np.array([-d[0]*.10,-1,-.10-(.12 if k<5 else 0)])*.42);p=p+v*ln/m;q=nk.find_nearest(tuple(p));c,no=np.array(q[0]),np.array(q[1]);g=.018+.012*lay;s_=(p-c)@no
            if s_<g:p=p+no*(g-s_)
            out.append(p+np.array([np.cos(a),0,-np.sin(a)])*.006*np.sin(k*.75+ph)*min(1,k/4))
        t=np.linspace(0,1,len(out));R=.0205*r.uniform(.8,1.2)*(.55+.9*np.sin(np.pi*np.clip(t*.8+.12,0,1)))*(1-smooth(t,.72,1.)*.9);tone=HAIR*r.uniform(.75,1.35);C=nd.gaussian_filter1d(np.array(out),1,axis=0,mode='nearest');X,F,U,N=tube(C,R,6,lambda q,b:.22*np.cos(b*3+q*7),flat=.62);w=between_bones(X,['hair_1','hair_2','hair_3']);k=1-smooth(X[:,1],J['hair_1'][1]-.03,J['hair_1'][1]+.05);w=w*k[:,None];w[:,P.B.index('head')]+=1-k;FG.put('silk|hair',X,F,U*[.9,1.3]+r.random(2),w,(tone*(1+.35*smooth(U[:,1:2],.1,.9))),N)
locks({1:30,2:26,3:26}[STAR],{1:.34,2:.36,3:.36}[STAR])
# the long guard down his back: leather faced with bronze plates
def guard(w0,w1,plates,tone):
    B_=[J[f'guard_{i}'] for i in (1,2,3)];end=B_[2]+[0,-.17,.005];C=np.array([HM[5][0]+[0,0,-.007],HM[2][0]+[0,0,-.010],HM[0][0]+[0,-.03,-.006],*B_[1:],end]);k=tidy(C);t=np.linspace(0,1,26);c=np.stack([np.interp(t*k[-1],k,C[:,i]) for i in range(3)],1);c=nd.gaussian_filter1d(c,1.6,axis=0,mode='nearest');tr=bvh(V,body.F)
    for i in range(5,len(c)):
        q=tr.find_nearest(tuple(c[i]));s_=(c[i]-np.array(q[0]))@np.array(q[1]);c[i]+=np.array(q[1])*max(0,.036-s_)*min(1,(i-4)/4)
    dn=n_(np.gradient(c,axis=0));lat=np.tile([1.,0,0],(26,1));nor=n_(np.cross(dn,lat));nor*=np.sign(-nor[:,2:3]);wd=np.interp(t,[0,.12,.8,1],[w0*.8,w0,w1,w1*.35]);u=np.linspace(-1,1,9);X=np.array([c[i]+lat[i]*x*wd[i]+nor[i]*(.010*(1-x*x)) for i in range(26) for x in u]);F=np.array([q for i in range(25) for j in range(8) for q in ((i*9+j,i*9+j+1,i*9+9+j),(i*9+j+1,i*9+10+j,i*9+9+j))]);N=normals(X,F)
    if (N[:,2]).sum()>0:F=F[:,::-1];N=-N
    ww=between_bones(X,['guard_1','guard_2','guard_3']);FG.put('silk|leather',X,F,np.c_[np.tile(u,26)*.3,np.repeat(t,9)*2.4],ww,LEATHER,N);FG.put('silk|leather',X-N*.004,F[:,::-1],np.c_[np.tile(u,26)*.3,np.repeat(t,9)*2.4],ww,LEATHER*.7,-N)
    for e in (0,8):SM.bead(X[e::9],.0045,'metal|metal',tone,ww[e::9],7,False)
    n=plates;tt=(np.arange(n)+.6)/n*.96;ii=np.clip((tt*25).astype(int),0,24);SM.scales(c[ii]+nor[ii]*.010,nor[ii],dn[ii],between_bones(c[ii],['guard_1','guard_2','guard_3']),(wd[ii]*1.78,np.full(n,.60/n*1.75)),'metal|metal',tone,.05,.002,.10,cols=7,rows=6)
# ------------------------------------------------------------------ belt: wide, laced, with raised rims
def belt(y0,y1,mat,tone,bulge=.020):
    A=np.linspace(0,2*np.pi,73);Y=np.linspace(y0,y1,13);R=np.array([girth(y,A[:-1]) for y in Y]);R=nd.gaussian_filter(R,(1.5,1.2),mode=('nearest','wrap'));R=np.c_[R,R[:,:1]]+bulge;v=np.linspace(0,1,13);R+=(.0075*(np.exp(-((v-.06)/.05)**2)+np.exp(-((v-.94)/.05)**2)))[:,None];X=np.array([[np.sin(a)*R[i,j],Y[i],-.005+np.cos(a)*R[i,j]] for i in range(13) for j,a in enumerate(A)]);m=73;F=np.array([q for i in range(12) for j in range(72) for q in ((i*m+j,i*m+j+1,i*m+m+j),(i*m+j+1,i*m+m+1+j,i*m+m+j))]);N=normals(X,F)
    if (N*(X*[1,0,1])).sum()<0:F=F[:,::-1];N=-N
    for i in range(13):N[i*m]=N[i*m+72]=n_(N[i*m]+N[i*m+72])
    k=np.clip((X[:,1]-y0)/(y1-y0),0,1);w=np.zeros((len(X),len(P.B)));w[:,P.B.index('hips')]=1-.75*smooth(k,.2,1);w[:,P.B.index('spine_01')]=.75*smooth(k,.2,1);FG.put(mat,X,F,np.c_[np.tile(A,13)*.9,np.repeat(v,m)*.7],w,tone,N);G=X.reshape(13,m,3);wg=w.reshape(13,m,-1)
    for i,r_ in ((0,.0055),(12,.0055)):SM.bead(G[i],r_,'metal|metal',METAL,wg[i],8,True)
    return G,wg,N.reshape(13,m,3)
BG,BW,BN=belt(.975,1.115,*(('metal|engraved',METAL*.90) if STAR>1 else ('silk|leather',LEATHER*1.1)))
if STAR==1:   # crossed laces all round, and a double row of studs
    for sg in (0,1):
        n=36;pts=[];ww=[]
        for q in range(n*4+1):
            j=q/(n*4)*72;z=abs(((q/4+sg)%2)-1);i=2.5+7*z;a,b=int(j)%72,int(i);pts.append(BG[b,a]*(1-(i-b))+BG[min(b+1,12),a]*(i-b)+(BG[b,(a+1)]-BG[b,a])*(j%1)+BN[b,a]*.0035);ww.append(BW[b,a])
        SM.bead(np.array(pts),.0030,'silk|leather',LEATHER*1.9,np.array(ww),5,True,step=.0125)
def sunburst(at,no,wt,r,tone=None):     # a round plate with a boss and rays, the sun of the kings of Hattusa
    tone=METAL if tone is None else tone;no=n_(np.array(no,float));u=n_(np.cross(no,[0,1,.01]));w=np.cross(no,u);SM.lathe(np.array([(-.10,1.),(.06,1.),(.17,.95),(.17,.88),(.10,.83),(.10,.34),(.20,.31),(.30,.22),(.36,.10),(.37,0)])*r*[1,1],at,no,'metal|metal',wt,tone,36);k=16;X=[];F=[]
    for i in range(k):
        a=i/k*2*np.pi;d=np.cos(a)*u+np.sin(a)*w;s_=np.cross(no,d);b=len(X);X+=[at+d*r*.33+no*r*.13,at+d*r*.55+s_*r*.075+no*r*.10,at+d*r*.82+no*r*.13,at+d*r*.55-s_*r*.075+no*r*.10,at+d*r*.55+no*r*.21];F+=[(b,b+1,b+4),(b+1,b+2,b+4),(b+2,b+3,b+4),(b+3,b,b+4)]
        for q_ in (.915,):v_,f_=boss(r*.055,40,1.);FG.put('metal|metal',v_+at+d*r*q_+no*r*.17,f_,v_[:,:2]*20,wt,tone)
    X=np.array(X);F=np.array(F);T=X[F].reshape(-1,3);fn=np.cross(T[1::3]-T[::3],T[2::3]-T[::3]);fl=(fn@no)<0;T3=T.reshape(-1,3,3);T3[fl]=T3[fl][:,::-1];T=T3.reshape(-1,3);FG.put('metal|metal',T,np.arange(len(T)).reshape(-1,3),T[:,:2]*8,wt,tone*1.12,np.repeat(n_(np.cross(T3[:,1]-T3[:,0],T3[:,2]-T3[:,0])),3,0))
sunburst(BG[6,0]+BN[6,0]*.006,[0,0,1],'hips',{1:.056,2:.064,3:.070}[STAR])
if STAR>1:
    for i in (9,18,54,63):SM.lathe(np.array([(0,.030),(.004,.030),(.007,.026),(.004,.022),(.004,.012),(.010,.008),(.011,0)])*.85,BG[6,i]+BN[6,i]*.002,BN[6,i],'metal|metal',BW[6,i],METAL,20)
def fringe(X,W,tone,rep):       # X: rows of a strip of cloth, top to bottom; cords hang down it
    a,b=X.shape[:2];P_=X.reshape(-1,3);F=np.array([q for i in range(a-1) for j in range(b-1) for q in ((i*b+j,i*b+b+j,i*b+j+1),(i*b+j+1,i*b+b+j,i*b+b+1+j))]);N=normals(P_,F)
    if (N*(P_*[1,0,1])).sum()<0:F=F[:,::-1];N=-N
    k=tidy(X[0]);FG.put('silk|fringe',P_,F,np.c_[np.tile(k/k[-1]*rep,a),np.repeat(np.linspace(.01,.99,a),b)],W,tone,N)
def hemfringe(X,W,ln,tone,rep,st=2):       # along the last row of a cloth
    e=X[-1,::st];d=n_(X[-1,::st]-X[-4,::st]);w=W.reshape(X.shape[0],X.shape[1],-1)[-1,::st];fringe(np.array([e-d*.006,e+d*ln*.5,e+d*ln]),np.vstack([w]*3),tone,rep)
# ------------------------------------------------------------------ the wrap skirt: hung on his own legs by the simulation, moved by ten light chains
def kweights(X):   # shared between the two nearest chains, and up into the hips
    a=np.arctan2(X[:,0],X[:,2]+.005)%(2*np.pi);f=a/(2*np.pi)*NK;i=np.floor(f).astype(int);t=f-i;t=t*t*(3-2*t);y=X[:,1];mid=(TOPK+HEM)/2;lo=smooth(-y,-(mid+.05),-(mid-.05));hip=smooth(y,TOPK-.045,TOPK-.005);W=np.zeros((len(X),len(P.B)))
    for c,w in ((i%NK,1-t),((i+1)%NK,t)):
        for k,q in ((1,1-lo),(2,lo)):W[np.arange(len(X)),[P.B.index(f'kilt_{z}_{k}') for z in c]]+=w*q*(1-hip)
    W[:,P.B.index('hips')]+=hip;return W
def kilt(mat,top,hem,nU=170,nV=30,out=.012,flare=.075,folds=19,seed=1,over=.55,slant=0.,frames=26):
    r=np.random.default_rng(seed);TH=np.linspace(-.30,2*np.pi-.30+over,nU);VV=np.linspace(0,1,nV);fo=np.cumsum(r.uniform(.5,1.5,nU));fo=fo/fo[-1]*2*np.pi*folds;leg=V[np.unique(body.F[(ARM[body.F].max(1)<.1)])];X=[]
    for v in VV:
        y=top-(top-hem)*v;near=leg[np.abs(leg[:,1]-y)<.03];D=np.c_[np.sin(TH),np.cos(TH)];r0=((near[:,[0,2]]+[0,.005])@D.T).max(0)+out+.012*(TH>2*np.pi-.35)+flare*v+.013*(np.sin(fo)*.5+.5)*smooth(v,0,.3)*1.4;yy=y+slant*v*np.clip((TH-2*np.pi+.30)/over,0,1)*-1;X.append(np.c_[D[:,0]*r0,np.broadcast_to(yy,nU),D[:,1]*r0-.005])
    X=np.array(X).reshape(-1,3);F=np.array([q for i in range(nV-1) for j in range(nU-1) for q in ((i*nU+j,i*nU+nU+j,i*nU+j+1),(i*nU+j+1,i*nU+nU+j,i*nU+nU+1+j))]);vc=np.repeat(VV,nU);uc=np.tile(np.linspace(0,1,nU),nV);lf=body.F[(ARM[body.F].max(1)<.1)&(V[body.F][:,:,1].max(1)<1.05)&(V[body.F][:,:,1].min(1)>.35)];X=drape(X,F,(vc<.05)*1.,[(V,lf)],frames=frames,thick=.007,stiff=9.);N=normals(X,F)
    if (N*(X*[1,0,1])).sum()<0:F=F[:,::-1];N=-N
    FG.put(mat,X,F,np.c_[uc,vc],kweights(X),np.ones(3),N);return X.reshape(nV,nU,3),N.reshape(nV,nU,3)
bands=[(0,.42,'vines'),(.41,.49,'solid'),(.505,.52,'solid'),(.535,.71,'diamonds'),(.725,.74,'solid'),(.755,.83,'solid'),(.84,.90,'dots'),(.91,.995,'solid')]
weave(FG.tag+'-kilt',2048,768,bands,CREAM,RED,RED*.55,tex=FG.tex,size=768,name='kilt',rep=40,border=[(0,.02,'solid'),(.026,.032,'solid')],wear=.7 if STAR==1 else .45,fray=.004)
KX,KN=kilt('silk|kilt',TOPK,HEM,flare=.10,*((126,22) if STAR>2 else (150,25)));hemfringe(KX,kweights(KX.reshape(-1,3)),.075,CORD,5);print('skirt',round(time.time()-T_),flush=True)
def lappet(off,deep,tone,rep,rows=5):       # a fringe that hangs from under the belt over the skirt, deepest in front
    nv,nu=KX.shape[:2];j=np.arange(0,nu,2);th=np.linspace(-.30,2*np.pi-.30+.55,nu)[j];L_=deep*(nv-1)*(.74+.26*np.cos(th)+.05*np.sin(th*9));X=[]
    for v in np.linspace(0,1,rows):
        r_=1+v*L_;i=np.clip(np.floor(r_).astype(int),0,nv-2);t=(r_-i)[:,None];X.append((KX[i,j]*(1-t)+KX[i+1,j]*t)+n_(KN[i,j]*(1-t)+KN[i+1,j]*t)*(off+.004*v))
    X=np.array(X);fringe(X,kweights(X.reshape(-1,3)),tone,rep)
if STAR==1:lappet(.008,.40,G_(170,56,40),4);lappet(.014,.27,G_(226,160,96),4.5)
if STAR==2:lappet(.020,.30,G_(236,166,88),4)
# ------------------------------------------------------------------ arms: the axe in his right hand, its blade curving back, claws behind; a tassel at the butt
at=HR['at'];put_=lambda f,g:(lambda p:at+p[:,0:1]*f+p[:,1:2]*g+p[:,2:3]*np.cross(f,g))
def shaft(lo,hi,r,bone='axe',at=at,g=axg):
    n=26;t=np.linspace(lo,hi,n);SM.tube(at+t[:,None]*g,np.full(n,r)*(1+.10*np.sin(t*40)),'silk|leather',bone,G_(112,76,48),12,uv=(1,3))
    for a_ in (-.045,.045,lo+.02):SM.lathe([(-.008,r),(-.007,r*1.25),(0,r*1.38),(.007,r*1.25),(.008,r)],at+g*a_,g,'metal|metal',bone,METAL,14)
    C=np.array([at+g*(-.042+.084*q)+(np.cos(q*2*np.pi*11)*HR['f']+np.sin(q*2*np.pi*11)*np.cross(HR['f'],g))*(r+.0012) for q in np.linspace(0,1,170)]);SM.bead(C,.0028,'silk|leather',LEATHER*.8,pick(bone,170),5,False,step=.005)
def seg(x,y,a,b):a,b=np.array(a),np.array(b);d=b-a;t=np.clip(((x-a[0])*d[0]+(y-a[1])*d[1])/(d@d),0,1);return np.hypot(x-a[0]-d[0]*t,y-a[1]-d[1]*t)
def axehead(x,y):   # shaft socket, a neck, a wide blade whose lower horn sweeps back, and claws behind
    sock=np.maximum(np.abs(x)-.022,np.abs(y)-.034);neck=np.maximum(np.maximum(x-.075,-x),np.abs(y+.05*np.maximum(x,0)*0)-(.020+.9*np.maximum(x-.02,0)**1.3));c1=np.hypot(x-.010,y+.004)-.118;c2=np.hypot(x+.030,y+.010)-.092;blade=np.maximum(np.maximum(c1,-c2),-(x-.030));claw=np.min([seg(x,y,(-.015,q*.022),(-.052,q*.030+.010))-.0065*(1-0*x) for q in (-1,0,1)],0)+np.maximum(-x-.015,0)*.10
    return join_(join_(np.minimum(sock,claw),neck,.012),blade,.010)
def join_(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
if STAR<3:
    shaft(-.19,SH,.0165);top=SH-.045;AX=1.42;SM.flat(axehead,(-.075,-.13,.14,.13),.0046,.0125,.62,lambda p:put_(axf,axg)(p*AX+[0,top,0]),'metal|metal','axe',METAL,edge=.010,edgetone=G_(255,226,180));SM.lathe(np.array([(-.040,.0115),(-.038,.017),(-.03,.0185),(.03,.0185),(.038,.017),(.040,.0115)])*AX,at+axg*top,axg,'metal|metal','axe',METAL,18);SM.lathe(np.array([(0,.0105),(.006,.013),(.014,.009),(.022,.0)])*1.5,at+axg*SH,axg,'metal|metal','axe',METAL,14)
def tassel(root,n=15,l=.19,tones=(RED,CREAM)):
    r=np.random.default_rng(3)
    for i in range(n):
        a=i*2.4;q=np.sqrt((i+.5)/n)*.028;C=np.array([root+[np.cos(a)*q*(.35+1.2*np.sin(np.pi*min(1,t*.8))),-.012-t*l*r.uniform(.98,1.02),np.sin(a)*q*(.35+1.2*np.sin(np.pi*min(1,t*.8)))] for t in np.linspace(0,1,8)]);X,F,U,N=tube(C,0.0088*np.array([.7,.9,1,1,1,.95,.8,.35]),6);FG.put('silk|hair',X,F,U*[.5,.6],between_bones(X,['tassel_1','tassel_2']),tones[i%len(tones)]*1.25,N)
    v_,f_=boss(.021,90,1.);FG.put('metal|metal',v_*[1,.8,1]+root+[0,-.008,0],f_,v_[:,:2]*8,'tassel_1',METAL)
tassel(J['tassel_1'])
# the short sword in its curved scabbard, slung at his left hip
def scabbard():
    o=BG[4,int(72*.19)]+BN[4,int(72*.19)]*.034;d=n_(np.array([.30,-.86,-.42]));C=bez([o-d*.13,o+d*.02,o+d*.20+[.0,0,-.012],o+d*.34+[0,.02,-.05],o+d*.40+[0,.055,-.095]],34);t=np.linspace(0,1,34);u=np.array([.55,0,.83]);R=np.interp(t,[0,.2,.75,.93,1],[.026,.031,.027,.020,.007]);SM.tube(C[7:],R[7:],'silk|leather','hips',G_(120,70,46),12,flat=.42,uv=(1,3),u0=u)
    SM.tube(C[:8],np.r_[.022,.022,.014,.014,.014,.014,.020,.026],'silk|leather','hips',G_(136,92,58),12,uv=(1,1));v_,f_=boss(.030,120,1.);FG.put('metal|metal',v_*[1,.75,1]+C[0],f_,v_[:,:2]*8,'hips',METAL)
    for q in (7,14,24,31):SM.bead(np.array([C[q]+R[q]*1.08*(np.cos(a)*n_(u-n_(C[q+1]-C[q-1])*(u@n_(C[q+1]-C[q-1])))+.46*np.sin(a)*np.cross(n_(C[q+1]-C[q-1]),u)) for a in np.linspace(0,2*np.pi,21)]),.0042,'metal|metal',METAL,pick('hips',21),7,True)
    a=BG[11,int(72*.05)]+BN[11,5]*.006;return C
SC=scabbard() if STAR==1 else None
# ------------------------------------------------------------------ stone still clinging to him: his own shape, thicker, rough and broken off
if STAR==1:
    nz3=Noise(77);Q0=body.finer(1);s_=Q0.m['still'];q3=nz3(s_,11,3);p=s_
    sh=lambda c,r:1-np.linalg.norm((p-np.array(c))/np.array(r),axis=1)
    sl=J['arm_L_01'];S=lambda b:P.J[b]+[0,P.g,0]
    f1=np.maximum(sh(S('arm_L_01')+[.015,.02,-.01],(.095,.100,.10)),sh(S('arm_L_01')+[-.09,.055,-.02],(.10,.06,.09)))+.26*q3;f2=sh(S('arm_R_01')+[-.0,.045,-.03],(.075,.06,.07))+.28*q3;k=S('leg_L_02')*.5+S('leg_L_03')*.5;f3=sh(k+[0,.02,.05],(.080,.18,.072))+.22*q3
    def rock(f,o_,seed,lumps,big_=1.):      # broken into flat faces like split limestone, standing thick off him, with a steep broken edge
        r=np.random.default_rng(seed);Q=Q0.cut(nd_smooth(Q0,np.clip(f,-1,1)*.1));L_=max(Q.loops,key=lambda l:tidy(Q.V[l])[-1])
        import scipy.sparse as sp;from scipy.sparse.csgraph import connected_components as cc
        n=len(Q.V);E=np.vstack([Q.F[:,[0,1]],Q.F[:,[1,2]]]);lab=cc(sp.coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),shape=(n,n)))[1];big=np.bincount(lab[Q.F[:,0]]).argmax();Q.F=Q.F[lab[Q.F[:,0]]==big];Q.loops=[l for l in Q.loops if lab[l[0]]==big]
        X=Q.V[np.unique(Q.F)];C=X[r.choice(len(X),max(8,len(X)//60),False)];i=cKDTree(C).query(Q.V+.006*np.c_[nz3(Q.V,30),nz3(Q.V+3,30),nz3(Q.V+7,30)])[1];lv=r.uniform(.45,1.25,len(C));sl=r.normal(size=(len(C),3))*.26;h=o_*lv[i]+((Q.V-C[i])*sl[i]).sum(1)+.0012*nz3(Q.V,90,2);e=np.full(n,1.)
        for l in Q.loops:e=np.minimum(e,cKDTree(Q.V[l]).query(Q.V)[0]/.014)
        o=np.maximum(.005,h*(.62+.38*smooth(e,0,1)));P_=Q.V+Q.N*o[:,None];T=P_[Q.F];fn=n_(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]));vn=normals(P_,Q.F);N_=n_(np.repeat(fn,3,0)*.9+vn[Q.F.ravel()]*.2);tone=G_(206,197,178)*(1+.12*(lv[i]-.85))[:,None];U=np.c_[np.arctan2(P_[:,0]-P_[:,0].mean(),P_[:,2]+.1)*.16,P_[:,1]]*6
        FG.put('silk|stone',T.reshape(-1,3),np.arange(len(T)*3).reshape(-1,3),U[Q.F.ravel()],Q.W[Q.F.ravel()],tone[Q.F.ravel()],N_)
        for l in Q.loops:
            a_=P_[l];b_=Q.V[l]-Q.N[l]*.004;m=len(l);F_=np.array([q for k in range(m-1) for q in ((k,k+1,m+k),(k+1,m+k+1,m+k))]);Y=np.vstack([a_,b_]);FG.put('silk|stone',Y,F_,np.vstack([U[l],U[l]+[0,.05]]),np.vstack([Q.W[l]]*2),G_(186,174,152),normals(Y,F_))
        from scipy.spatial import ConvexHull      # split lumps standing proud of it, so it reads as rock and not as cloth
        pick_=np.unique(Q.F);far_=e[pick_]>.75;pick_=pick_[far_];got=[]
        for q in r.permutation(pick_):
            if len(got)>=lumps:break
            if all(np.linalg.norm(Q.V[q]-Q.V[g])>.036 for g in got):got.append(q)
        for q in got:
            n_q=Q.N[q];u=n_(np.cross(n_q,[.3,.8,.5]));w=np.cross(n_q,u);pt=r.normal(size=(16,3));pt=n_(pt)*[1,1,1]*r.uniform(.85,1.,(16,1));sz=r.uniform(.022,.040)*big_;pt=pt*[sz,sz*r.uniform(.6,1.),o_*1.15];X=Q.V[q]+n_q*o_*.75+pt[:,:1]*u+pt[:,1:2]*w+pt[:,2:]*n_q;hl=orient(X,ConvexHull(X).simplices);T=X[hl];fn=n_(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]));FG.put('silk|stone',T.reshape(-1,3),np.arange(len(T)*3).reshape(-1,3),(T.reshape(-1,3)[:,:2]+T.reshape(-1,3)[:,2:])*6+r.random(2),np.repeat(Q.W[q][None],len(T)*3,0),G_(212,203,184)*r.uniform(.88,1.08),np.repeat(fn,3,0))
    def nd_smooth(Q,f,n=5):
        import scipy.sparse as sp;E=np.vstack([Q.F[:,[0,1]],Q.F[:,[1,2]],Q.F[:,[2,0]]]);A=sp.coo_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(len(Q.V),)*2).tocsr();A.data[:]=1;d=np.maximum(np.asarray(A.sum(1)).ravel(),1)
        for _ in range(n):f=.5*f+.5*(A@f)/d
        return f
    rock(f1,.026,1,44,1.05)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'watcher_armour.py')).read()) if STAR>1 else None
# ------------------------------------------------------------------ light and shade over everything, and out
def settle(n=22,far=.16):
    al=[(k,q) for k,l in FG.p.items() for q in l];tr=bvh(np.vstack([q[0] for k,q in al]),np.vstack([q[1]+o for (k,q),o in zip(al,np.r_[0,np.cumsum([len(q[0]) for k,q in al])[:-1]])]))
    for k,l in FG.p.items():
        for i,(X,F,N,U,W,C) in enumerate(l):a=ambient(X,N,F,[tr],n,far);l[i]=(X,F,N,U,W,np.asarray(C)*(.30+.70*np.clip(a*1.2,0,1))[:,None]**np.array([.92,1.03,1.08]))
settle();FG.out();json.dump(dict(up=P.UP,order=P.B,hands={k:{a:list(map(float,b)) for a,b in v.items()} for k,v in M0.hand.items()}),open(FG.tag+'-bones.json','w'));print('done',round(time.time()-T_))
