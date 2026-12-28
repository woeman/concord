# Og, the last giant (Deuteronomy 3:11; Talmud, Berachot 54b): python og.py STAR      (KEEP=1 keeps his painted skin)
import bpy,sys,os,time,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from rags import *;from skin import skin
from move import Mover
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True);KEEP=int(os.environ.get('KEEP') or 0);v3=lambda *a:np.array(a,float)
FACE={'nose/nose-hump-incr':.45,'nose/nose-scale-vert-incr':.35,'nose/nose-scale-depth-incr':.45,'nose/nose-scale-horiz-incr':.45,'eyebrows/eyebrows-trans-down':.35,'eyebrows/eyebrows-trans-forward':1.,'eyebrows/eyebrows-angle-down':.75,'cheek/*-cheek-bones-incr':.7,'head/head-rectangular':.25,'head/head-age-incr':{1:.65,2:.35,3:.85}[STAR],'mouth/mouth-laugh-lines-in':.5,'cheek/*-cheek-volume-decr':{1:.5,2:.0,3:.5}[STAR],'chin/chin-width-incr':.6,'chin/chin-prominent-incr':.5,'head/head-square':.5,'eyes/*-eye-height2-decr':.3,'mouth/mouth-angles-down':.4}
big={1:.85,2:1.05,3:1.1}[STAR]
BODY={'torso/measure-shoulder-dist-incr':.7,'neck/neck-scale-horiz-incr':.9,'neck/neck-scale-depth-incr':.8,'torso/torso-vshape-incr':.6*big,'torso/torso-muscle-dorsi-incr':1.*big,'torso/torso-muscle-pectoral-incr':1.*big,'torso/torso-scale-depth-incr':.55*big,'arms/*-upperarm-shoulder-muscle-incr':1.*big,'arms/*-upperarm-muscle-incr':1.15*big,'torso/torso-scale-horiz-incr':.7*big,'arms/*-lowerarm-muscle-incr':1.1*big,'legs/*-lowerleg-muscle-incr':.75*big,'legs/*-upperleg-muscle-incr':.9*big,'legs/*-lowerleg-scale-horiz-incr':.1,'legs/*-upperleg-scale-horiz-incr':.3,'stomach/stomach-tone-incr':{1:.8,2:.2,3:1.}[STAR],'stomach/stomach-pregnant-incr':{1:0,2:.12,3:0}[STAR]}
fat={1:1.0,2:1.7,3:1.35}[STAR]
P=Person(man({1:.55,2:.45,3:.62}[STAR],{1:.36,2:.62,3:.42}[STAR],(.8,.1,.1),FACE,BODY),head={1:1.20,2:1.16,3:1.18}[STAR],hand={1:1.46,2:1.52,3:1.55}[STAR],foot=1.30,thick={k:v*fat for k,v in {'arm_*_01':.014,'arm_*_02':.018,'arm_*_twist':.018,'arm_*_collar':.012,'leg_*_01':.011,'leg_*_02':.008,'spine_03':.014,'spine_02':.012,'spine_01':.010,'neck_01':.018}.items()});J=P.J;S=P.S
F_=np.array(tris([[c[0] for c in q] for q in P.F['body']]));ix=lambda *k:[i for i,b in enumerate(P.B) if b.startswith(k)];_h=P.W[:,ix('fist','index','thumb','head','jaw')].sum(1);u_=np.unique(F_);A_,d_=rings(P.V,F_);V=P.V+(P.V-eased(P.V,F_,14,A=(A_,d_)))*({1:1.2,2:.9,3:1.5}[STAR]*(1-np.clip(_h*1.3,0,1))*(1-.85*np.clip(P.W[:,ix('leg')].sum(1),0,1)))[:,None];_l=P.W[:,ix('leg')].sum(1);_n=normals(V,F_);V=V-_n*(({1:.026,2:.018,3:.022}[STAR])*np.clip(_l,0,1)*smooth(V[:,1],.50,.62)*(1-smooth(V[:,1],.86,.95)))[:,None];P.V=V      # his thighs, a little slimmer under the cloth
      # and below it a real knee: the cap, the hollows beside it, the band under it and the edge of the shin
for S_ in 'LR':
    k_=J[f'leg_{S_}_02'];a_=J[f'leg_{S_}_03'];q_=V-k_;ft=smooth(_n[:,2],.05,.75)*np.clip(_l,0,1);g_=lambda x,y,rx,ry:np.exp(-((q_[:,0]-x)/rx)**2-((q_[:,1]-y)/ry)**2)*ft;m_=np.sign(k_[0])
    t_=np.clip(-q_[:,1]/(k_[1]-a_[1]),0,1.2);cx=(a_[0]-k_[0])*t_;sh_=np.exp(-((q_[:,0]-cx)/.013)**2)*smooth(t_,.12,.25)*(1-smooth(t_,.75,.95))*ft
    V=V+_n*.62*(.017*g_(0,.012,.030,.034)-.012*g_(.046,.004,.016,.045)-.012*g_(-.046,.004,.016,.045)-.010*g_(0,-.045,.045,.012)+.009*g_(0,-.072,.017,.022)-.009*g_(0,.062,.030,.014)+.006*sh_)[:,None]
if STAR==1:      # he stands bent-kneed under the load: the top of the knee is kept in under the hem
    for S_ in 'LR':q_=V-J[f'leg_{S_}_02'];V=V-np.array([0,0,1.])*(.030*np.exp(-((q_[:,1]-.075)/.055)**2)*smooth(q_[:,2],-.01,.05)*np.clip(_l,0,1))[:,None]
P.V=V
SK={1:G_(162,119,80),2:G_(146,107,73),3:G_(138,101,70)}[STAR];HAIR={1:G_(172,158,138),2:G_(98,72,52),3:G_(250,248,242)}[STAR];LIN={1:G_(150,120,82),2:G_(122,98,70),3:G_(136,108,72)}[STAR];IRON=G_(112,82,66);HIDE=G_(104,64,42)
M0=Mover(P);HR,HL=M0.hand['R'],M0.hand['L'];R=Rags.__new__(Rags)
if STAR==2:P.add('club','arm_R_03',HR['at'])
else:P.add('load','root',{1:v3(0,1.86,-.24),3:v3(0,1.97,-.24)}[STAR])
FG0=Figure(f'o{STAR}',P.B,P.J);SM=Smith(FG0,P.B,1.4);R=Rags(FG0,SM,P,V,F_,P.W,('mud','hair','grain','bark') if STAR>1 else ('mud','hair','grain'));TOPK={1:1.05,2:1.06,3:1.06}[STAR];R.joints(TOPK,{1:.50,2:.44,3:.52}[STAR])
BC=[('beard_1','head')]+[(f'beard_{i}',f'beard_{i-1}') for i in range(2,{1:3,2:3,3:6}[STAR])];LB={1:.31,2:.30,3:1.22}[STAR]
chin=P.hd([0,.722,.140]);ctr=curve([chin+v3(0,.02,0),chin+v3(0,-.10,.045),chin+v3(0,-LB*.5,.065 if STAR<3 else .13),chin+v3(.02 if STAR==3 else 0,-LB,.055 if STAR<3 else .10)],80)
for k,(b,u) in enumerate(BC):P.add(b,u,ctr[int((k+.15)/len(BC)*79)])
P.W=np.c_[P.W,np.zeros((len(P.W),len(P.B)-P.W.shape[1]))] if P.W.shape[1]<len(P.B) else P.W;FG0.B=P.B;SM.B=P.B;R.W=P.W;FG=FG0
W1=lambda n:FG.bone(n,1)[0];pick=lambda n,k:np.repeat(W1(n)[None],k,0)
L=dict(skin=SK,hair={1:HAIR*.8,2:SK*.72,3:HAIR*.75}[STAR],age={1:1.,2:.6,3:1.15}[STAR],dust={1:.55,2:.25,3:.22}[STAR],dusty=G_(120,98,74),stubble=.9,iris=G_(120,84,44));_a=R.arm;HID=(V[:,1]<TOPK-.07)&(V[:,1]>{1:.545,2:.64,3:.64}[STAR])&(_a<.05)
_c=f'/tmp/og-skin{STAR}.pkl'
if KEEP and os.path.exists(_c):a,b,P.eye=pickle.load(open(_c,'rb'));FG.p={k:[(q[0],q[1],q[2],q[3],np.c_[q[4],np.zeros((len(q[4]),max(0,len(P.B)-q[4].shape[1])))],q[5]) for q in l] for k,l in a.items()};FG.tex.update(b)
else:
    t0=dict(FG.tex);skin(P,FG,FG.tag,L,hide=HID,sizes=(1024,2048),out=(448,832),seed=STAR);pickle.dump((FG.p,{k:v for k,v in FG.tex.items() if k not in t0},P.eye),open(_c,'wb'))
now('skin');stuffs(FG.tex,seed=28,tarnish=1.,tag=FG.tag+'-')
for l in FG.p.values():      # the courts are lit from above and behind: his face carries a little light of its own
    for i,q in enumerate(l):
        c=np.broadcast_to(np.asarray(q[5],float),(len(q[0]),3));k=smooth(q[0][:,1],P.hd([0,.70,.1])[1],P.hd([0,.76,.1])[1])*smooth(q[0][:,2],.0,.10);l[i]=(*q[:5],c*(1+.38*k)[:,None])
# ------------------------------------------------------------------ beard, moustache and hair: thick locks, laid from the ears down to the chin
HEADT=bvh(V,F_);nb=len(BC);ks=np.array([(k+.15)/nb for k in range(nb)])
def beardw(t):
    W=np.zeros((len(t),len(P.B)));k=np.clip(np.interp(t,np.r_[ks,1.2],np.arange(nb+1)),0,nb-.001);i=np.minimum(k.astype(int),nb-1);f=smooth(k-i,.35,1.);n=np.arange(len(t));B=[P.B.index(b) for b,_ in BC];hd=smooth(t,.02,.20);W[n,np.array(B)[i]]+=(1-f)*hd;W[n,np.array(B)[np.minimum(i+1,nb-1)]]+=f*hd;W[:,P.B.index('jaw')]+=(1-hd);return W
def snap(p,o=.004):q=HEADT.find_nearest(tuple(p));return np.array(q[0])+np.array(q[1])*o,np.array(q[1])
NL={1:(17,15,11),2:(19,17,13),3:(21,19,15)}[STAR];LW={1:.025,2:.022,3:.030}[STAR];r=np.random.default_rng(40+STAR);wide={1:.070,2:.085,3:.115}[STAR]
for lay,n in enumerate(NL):
    for i in range(n):
        a=(i+.5)/n*2-1;ax=abs(a);sg=np.sign(a);w=lay/2     # along the jaw: chin, corner, ear
        root=P.hd([sg*np.interp(ax,[0,.35,.7,1],[0,.036,.060,.069]),np.interp(ax,[0,.35,.7,1],[.728,.733,.752,.800])+.014*w+.004*r.normal(),np.interp(ax,[0,.35,.7,1],[.150,.132,.088,.055])]);root,no=snap(root,.002)
        end=np.clip(({1:.95,2:.95,3:.97}[STAR]-.50*ax**1.3-.14*w*(STAR<3)-.30*w*r.random())*r.uniform(.86,1.05),.12,1.);m=int(8+end*{1:7,2:7,3:22}[STAR]);t=np.linspace(0,1,m);q=t*end;C_=np.array([np.interp(q,np.linspace(0,1,80),ctr[:,j]) for j in range(3)]).T
        spread=wide*(1-.75*smooth(q,.35,1.))*a*(1.0-.25*w);dep=(.030+.022*(w-.4))*np.sqrt(max(.05,1-a*a*.8))*(1-.5*q);ph=r.uniform(0,6.28);wv=(.010+.018*(STAR==3))*np.sin(q*(9 if STAR<3 else 17)+ph)
        G=C_+np.c_[spread+wv,0*t,dep+.6*wv*np.cos(ph)];k=smooth(t,0,.30 if STAR<3 else .16)[:,None];st=root+no*(.012+.010*w)*np.minimum(t*8,1)[:,None]+(v3(0,-1,0)*.7+no*.3)*(t*end*LB)[:,None]*(1-k*.0);C=st*(1-k)+G*k;C[0]=root-no*.006;C=nd.gaussian_filter1d(C,.8,axis=0,mode='nearest')
        Rr=LW*r.uniform(.8,1.2)*(.50+.75*np.sin(np.pi*np.clip(t*.75+.15,0,1)))*(1-.93*smooth(t,.66,1.));R.lock(C,Rr,HAIR*r.uniform(.72,1.12),beardw(q),5 if STAR==3 else 6,.60,1.2+3*(STAR==3),seed=i+lay*7)
for sg in (-1,1):      # moustache
    for i in range(4):
        root,no=snap(P.hd([sg*(.004+.008*i),.7655-.001*i,.165]),.003);e=P.hd([sg*(.030+.012*i),.722-.012*i*(1 if STAR<3 else 2.2)-(.03 if STAR==3 else 0),.158-.006*i]);C=bez([root-no*.003,root+no*.014+v3(sg*.018,-.002,0),e+v3(0,.03,.016),e],10);t=np.linspace(0,1,10);R.lock(C,.0125*(1.1 if STAR<3 else 1.3)*(.5+.75*np.sin(np.pi*np.clip(t*.75+.15,0,1)))*(1-.92*smooth(t,.6,1)),HAIR*r.uniform(.8,1.12),beardw(t*.12),6,.65,seed=i)
    for i in range(3):      # brows like ledges
        at_=P.hd([sg*(.012+.013*i),.84,.155]);at_[1]=P.eye[1]+.036+.002*i;root,no=snap(at_,.002);e=root+v3(sg*.022,.004-.004*i,-.004);C=bez([root-no*.003,root+no*.007+v3(sg*.008,.001,0),e+no*.003],6);R.lock(C,.0062*np.array([.6,1,1.05,.9,.6,.1]),HAIR*.85,pick('head',6),5,.7,seed=i)
if STAR!=2:
    n={1:30,3:34}[STAR];ln={1:.17,3:.36}[STAR]
    for i in range(n):
        a=np.pi+(i+.5-n/2)/n*{1:4.5,3:4.3}[STAR]+r.normal()*.05;lay=i%3;y=P.eye[1]+{0:.080,1:.058,2:.026}[lay];d=v3(np.sin(a),0,np.cos(a));h=HEADT.ray_cast(tuple(P.hd([0,y,.045])+d*.4),tuple(-d),.4)
        if h[0] is None:continue
        p=np.array(h[0]);out=[p-d*.008,p+d*(.012+.004*lay)+v3(0,.004,0)];v=n_(d*.5+v3(0,-1,-.12));ph=r.uniform(0,6.28);L_=ln*(1-.30*abs(np.sin(a)))*r.uniform(.8,1.15);m=8 if STAR==1 else 13
        for k in range(m):
            v=n_(v*.7+v3(-d[0]*.05,-1,-.12)*.45);p=out[-1]+v*L_/m;q=HEADT.find_nearest(tuple(p));c,no=np.array(q[0]),np.array(q[1]);s_=(p-c)@no;g=.016+.008*lay
            if s_<g:p=p+no*(g-s_)
            out.append(p+v3(np.cos(a),0,-np.sin(a))*.005*np.sin(k*.9+ph))
        t=np.linspace(0,1,len(out));R.lock(nd.gaussian_filter1d(np.array(out),.8,axis=0,mode='nearest'),{1:.021,3:.024}[STAR]*r.uniform(.8,1.2)*(.6+.6*np.sin(np.pi*np.clip(t*.8+.12,0,1)))*(1-.92*smooth(t,.66,1)),HAIR*r.uniform(.70,1.08),pick('head',len(out))*(1-.6*smooth(t,.4,1)[:,None])+pick('spine_03',len(out))*(.6*smooth(t,.4,1)[:,None]),5,.6,1.6,seed=i)
now('hair')
# ------------------------------------------------------------------ what he wears
R.skirt(LIN,rag={1:.36,2:.40,3:.36}[STAR],seed=10+STAR,folds=13,slim=.68,flare={1:.02,2:.025,3:.02}[STAR],nU=132)
for i,(dy,r_,l_) in enumerate(((-.030,.027,.004),(.010,.031,.010),(.048,.022,.004))):R.roll(TOPK-.02+dy,r_,LIN*(.98-.10*i),i,l_)
BB=Surface(V,F_,P.W);nz=Noise(5)
if STAR==1:      # one end of the cloth goes up over his left shoulder
    x,y=V[:,0],V[:,1];f=np.minimum.reduce([(x*.80-(y-1.10)*.42+.125),(y-1.03),.34-(_a)*1.1,(.175+.05*nz(V,9.,2)+.35*(1.5-y)-np.abs(x-.02)*.55)]);f=np.where((_h>.05)|(P.W[:,P.B.index('neck_01')]>.55),-.1,f+.012*nz(V,14.,2));K=BB.cut(f);K.eased(5,.5);w=K.W.copy();SM.shell(K,'silk|mud',LIN*(.95+.10*nz(K.V,20.)[:,None]),.016+.006*np.sin(K.V[:,0]*60+K.V[:,1]*45),.010,4.,rim=.0085,rimtone=LIN*.6)
if STAR==2:
    MT='metal|metal'
    def rod(p,q,r_,W,tone=IRON,bow=0,n=8):p,q=np.array(p,float),np.array(q,float);t=np.linspace(0,1,n)[:,None];SM.tube(p*(1-t)+q*t+v3(0,0,1)*bow*np.sin(np.pi*t),np.full(n,r_),MT,W,tone,8,uv=(1,4))
    knob=lambda p,r_,W,ax=(0,1,0):SM.lathe([(-1.5*r_,.6*r_),(-1.1*r_,1.1*r_),(-.7*r_,.7*r_),(-.45*r_,1.0*r_),(.1*r_,1.35*r_),(.7*r_,1.15*r_),(1.15*r_,.5*r_),(1.3*r_,.0)],p,ax,MT,W,IRON*1.15,12)
    bod=lambda y:'spine_03' if y>1.24 else 'spine_02';y0,y1=.93,1.40;zf=lambda x,y:R.girth(np.array([y]),np.array([np.arctan2(x,.22)]))[0]
    front=lambda x:max(max(zf(x,y)*np.cos(np.arctan2(x,.22)) for y in (1.05,1.15,1.25,1.34)),.0)+.052;Z={x:front(x) for x in np.linspace(-.20,.20,9)};zz=lambda x:np.interp(x,list(Z),list(Z.values()));WB=W1('spine_02')*.6+W1('spine_03')*.4
    for sg in (-1,1):SM.tube(np.array([v3(sg*.215,y,zz(sg*.20)) for y in np.linspace(y0-.05,y1+.05,8)]),np.full(8,.0165),MT,WB,IRON*1.05,10,uv=(1,4));knob(v3(sg*.215,y1+.075,zz(.2)),.024,WB);knob(v3(sg*.215,y0-.07,zz(.2)),.022,WB,(0,-1,0))
    for y,rr,h in ((y0+.05,.0120,0),(y0+.17,.0120,0),(1.24,.0175,1),(y1-.03,.0120,0)):x=np.linspace(-.215,.215,14);SM.tube(np.c_[x,np.full(14,y),[zz(q)+.002 for q in x]],np.full(14,rr),MT,WB,IRON*(.92 if h else 1.),8,flat=1.5 if h else 1.,uv=(1,4))
    for x in np.linspace(-.155,.155,5):SM.tube(np.array([v3(x,y,zz(x)-.004) for y in (y0+.05,1.1,1.25,y1-.03)]),np.full(4,.0088),MT,WB,IRON*.95,7,uv=(1,4))
    bz=-(R.girth(np.array([1.30]),np.array([np.pi]))[0]+.075)      # the head of the bed stands up behind him
    for sg in (-1,1):SM.tube(np.array([v3(sg*.275,y,bz) for y in np.linspace(1.02,1.80,9)]),np.full(9,.0180),MT,'spine_03',IRON*1.05,10,uv=(1,6));knob(v3(sg*.275,1.835,bz),.030,'spine_03');knob(v3(sg*.275,1.0,bz),.024,'spine_03',(0,-1,0))
    for y,rr in ((1.74,.0135),(1.56,.0120),(1.12,.0135)):rod((-.275,y,bz),(.275,y,bz),rr,'spine_03')
    for x in np.linspace(-.19,.19,5):rod((x,1.12,bz),(x,1.74,bz),.0090,'spine_03',IRON*.95,n=5)
    for sg in (-1,1):      # leather over the shoulders and round the ribs
        C=curve([v3(sg*.200,1.385,zz(.2)),v3(sg*.165,1.47,.12),v3(sg*.155,1.535,.02),v3(sg*.17,1.49,-.11),v3(sg*.22,1.36,bz+.02)],40);C=np.array([(lambda q:c+np.array(q[1])*max(0,.018-(c-np.array(q[0]))@np.array(q[1])))(HEADT.find_nearest(tuple(c))) for c in C]);C=nd.gaussian_filter1d(C,2,axis=0,mode='nearest');X,F,U,N=tube(C,np.full(40,.026),8,None,.32,u0=n_(np.cross(C[20]-C[18],[0,1,0]))) if False else tube(C,np.full(40,.016),8);FG.put('silk|leather',X,F,U*[1,5],'spine_03',HIDE,N)
        for y in (1.24,.98):
            A=np.linspace(np.pi/2*.75,np.pi*.86,16)*sg;g=R.girth(np.full(16,y),A)+.024;C=np.c_[np.sin(A)*g,np.full(16,y),np.cos(A)*g-.005];C[0]=[sg*.215,y,zz(.2)];C[-1]=[sg*.265,y+.01,bz];SM.bead(C,.015,'silk|leather',HIDE*.9,np.repeat(WB[None],16,0),7,False,step=.03)
    def cage(a,b,bone,t0,t1,r_,bars=7):      # a length of bed rail bent round an arm
        A,B=J[a],J[b];d=n_(B-A);u=n_(np.cross(d,[0,0,1]));w=np.cross(d,u);ang=np.linspace(0,2*np.pi,25);rad=[]
        for t in np.linspace(t0,t1,4):
            c=A+(B-A)*t;hh=[]
            for q in ang[:-1:2]:
                o=u*np.cos(q)+w*np.sin(q);h=HEADT.ray_cast(tuple(c+o*.2),tuple(-o),.2);hh.append(.2-h[3] if h[0] is not None else r_)
            rad.append(np.clip(max(hh),.03,.135))
        rad=np.maximum(np.array(rad)+.014,0)
        for t,q in ((t0,rad[0]),((t0+t1)/2,rad[1:3].max()),(t1,rad[3])):c=A+(B-A)*t;SM.bead(c+np.cos(ang)[:,None]*u*q+np.sin(ang)[:,None]*w*q,.0085,MT,IRON*.95,pick(bone,25),7,True,step=.024)
        for i in range(bars):q=i/bars*2*np.pi;o=u*np.cos(q)+w*np.sin(q);SM.tube(np.array([A+(B-A)*t+o*(np.interp(t,np.linspace(t0,t1,4),rad)+.004) for t in np.linspace(t0-.05,t1+.05,5)]),np.full(5,.0085),MT,bone,IRON*1.05,6,uv=(1,3))
    cage('arm_R_01','arm_R_02','arm_R_01',.40,.82,.09);cage('arm_R_02','arm_R_03','arm_R_twist',.35,.88,.08);cage('arm_L_02','arm_L_03','arm_L_twist',.35,.88,.08)
    # a tree for a club, torn up and not much trimmed
    at,g_,f_=HR['at'],HR['g'],HR['f'];s_g=np.cross(g_,f_);BK=G_(122,98,72);ts=np.linspace(-.34,.98,34);nr=Noise(3);C=at+ts[:,None]*g_+f_*(.018*np.sin(ts*4))[:,None]*smooth(np.abs(ts),.08,.3)[:,None];Rr=np.interp(ts,[-.34,-.1,.1,.5,.98],[.040,.036,.036,.066,.105])*(1+.10*np.sin(ts*21))
    X,F,U,N=tube(C,Rr,18,lambda q,a:.16*np.cos(a*5+q*4)+.07*np.cos(a*9-q*7),cap=True);FG.put('silk|bark',X,F,U*[2,3.2],'club',BK*(.80+.25*np.cos(U[:,:1]*2*np.pi*5+U[:,1:]*4)),normals(X,F))
    r=np.random.default_rng(8)
    for e,sg,n,q in ((C[-1],1,17,.105),(C[0],-1,8,.040)):      # splinters where it broke
        for i in range(n):a=r.uniform(0,6.28);k=np.sqrt(r.random())*q*.92;o=np.cos(a)*f_+np.sin(a)*s_g;p=e+o*k-g_*sg*.02;h=r.uniform(.05,.16)*(1 if sg>0 else .6);SM.tube(np.array([p,p+g_*sg*h*.6+o*.008,p+g_*sg*h+o*.016]),np.array([.022,.016,.002])*(1 if sg>0 else .6),'silk|bark','club',G_(176,138,94)*r.uniform(.8,1.1),5,uv=(.5,.6))
    for t,a,h in ((.42,.4,.13),(.60,2.9,.17),(.74,4.6,.11),(.30,5.2,.08),(.86,1.6,.12)):o=np.cos(a)*f_+np.sin(a)*s_g;p=at+g_*t;SM.tube(bez([p,p+o*(.08+.02),p+o*(.08+h*.6)+g_*h*.5,p+o*(.08+h*.7)+g_*h],8),np.linspace(.030,.010,8),'silk|bark','club',BK*.95,7,uv=(1,1.5))
    r=np.random.default_rng(2);u=np.linspace(-1,1,7)      # a red patch hanging at the front
    X=np.array([[x*.085,TOPK-.06-t*(.24+.03*np.cos(x*7)),.03+R.girth(np.array([TOPK-.06]),np.array([0.]))[0]+.050+.05*t+.010*np.cos(x*6)] for t in np.linspace(0,1,8) for x in u]);F=np.array([q for i in range(7) for j in range(6) for q in ((i*7+j,i*7+7+j,i*7+j+1),(i*7+j+1,i*7+7+j,i*7+8+j))]);N=normals(X,F);sg=np.sign(N[:,2].sum());FG.put('silk|mud',X,F if sg>0 else F[:,::-1],np.c_[X[:,0]*4,X[:,1]*4],R.kw(X),G_(124,62,44),N*sg)
now('dressed');exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'og_load.py')).read()) if STAR!=2 else None
if not os.environ.get('QUICK'):settle(FG,skip=('silk|eye','hide|head','hide|trunk'))
FG.out();json.dump(dict(up=P.UP,order=P.B,hands={k:{a:list(map(float,b)) for a,b in v.items()} for k,v in M0.hand.items()}),open(FG.tag+'-bones.json','w'));now('done')
