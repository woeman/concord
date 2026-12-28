# How the Ginnaye move: python ginnaye_moves.py STAR [clip,clip]     (after ginnaye.py)
# Each man is moved by himself, a breath behind or before the next, and then the line is put together. They strike as one.
import sys,os,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from move import *
import move
from ginnaye_line import *
STAR=int(sys.argv[1]);tag=f'j{STAR}';info=json.load(open(tag+'-bones.json'));TAU=2*np.pi;sin,cos=np.sin,np.cos
if STAR==1:P=figure(tag)
else:
    class Body:pass
    P=Body();P.J={k:np.array(v) for k,v in info['man']['J'].items()};P.UP=info['man']['UP'];P.B=info['man']['B']
J=P.J;LEGS=[(f'leg_{s}_01',f'leg_{s}_02',.105) for s in 'LR']+[(f'leg_{s}_02',f'leg_{s}_03',.080) for s in 'LR'];ch=[]
if STAR==1:
    for i in range(8):a,b=J[f'kilt_{i}_1'],J[f'kilt_{i}_2'];an=i/8*TAU;ch.append(dict(bones=[f'kilt_{i}_1',f'kilt_{i}_2'],tip=b+(b-a),k=(130,65),c=9,g=6,r=.012,lim=(38,40),hit=LEGS)|{'with':('leg_L_01','leg_R_01',float(np.clip(.5+1.3*sin(an),0,1)),.90 if cos(an)>-.2 else .60)})
else:
    for S,m in (('L',1),('R',-1)):
        B=[f'tail_{S}_{k+1}' for k in range(LINKS)];d=np.array([m*.07,-.36,-.05]);ch.append(dict(bones=B,tip=J[B[-1]]+d*(1 if LINKS==2 else 1.8),k=[85,45][:LINKS],c=6,g=4,r=.03,lim=[30,38][:LINKS])|{'with':(f'leg_{S}_01','hips',.5,.55)})
LAG=[0,.018,.030,.045,.055];NOD=[0,1,-1,.6,-.7]
def lunge(k=1.):return dict(fL=(W_,.05+.33*k,0,8,0),fR=(W_+.02,-.04-.14*k,0,34,24))
BACK=dict(fL=(W_,.16,.04,14,0),fR=(W_,-.06,0,24,3))
def script(i):
    k=MEN[i][6];S=STAND(i);round_=k=='round';h0=S['hips'][1];C={};q=NOD[i];g=k=='great'
    fwd=dict(L=(.52,-.14,.70),Le=(.62,.12,1.)) if round_ else dict(L=(.10,-.14,.80)) if g else {}
    guard=dict(L=(.10,-.26,.62),Le=(0,.05,1.)) if round_ else {}
    away=dict(L=(.42,-.52,-.12),La=(0,.2,1)) if not (round_ or g) else {}
    up=.19 if k in ('great','lean') else 0;hi=up*2.2;lv=up*1.3;aim=dict(Ra=(-.85,.06,1),Rp=(1,-.2,-.6));sh=lambda x=0,y=0,z=0,a=0,b=0,c=0:dict(sh=(x,y,z),sr=(a,b,c)) if g else {}
    def breathe(n=2,k_=1.):
        def f(u,v):b=sin(TAU*(u*n+i*.13));v['hips'][1]+=.005*b*k_;v['spine'][0]-=1.3*b*k_;v['L'][1]+=.010*b*k_;v['R'][1]+=.006*b*k_
        return f
    C['idle']=(4.8,[(0,{}),(.25,dict(head=(3,-16-7*q,0),hips=(-.010,-.018,0),spine=(2,-3,0))),(.48,dict(head=(3,4*q,0))),(.72,dict(head=(3,16-6*q,0),hips=(.010,-.018,0),spine=(2,3,0))),(1,{})],breathe(),True)
    def step(t,st,duty,lift):
        if t<duty:a=t/duty;return st*(.5-a),0.,-14*max(0,1-a/.18)+26*max(0,(a-.62)/.38)**1.5
        a=(t-duty)/(1-duty);return st*(-.5+a*a*(3-2*a)),lift*sin(np.pi*a)**1.2,26*(1-a)**1.5-14*max(0,(a-.55)/.45)
    def walk(u,v):
        u=u+LAG[i]*.8;c=cos(TAU*u)
        for f,ph in (('fL',0.),('fR',.5)):z,y,h=step((u+ph)%1,.56,.60,.085);v[f]=np.array([W_-.01,z+.02,y,10,h])
        sw=cos(TAU*(u-.29));v['hips']=np.array([.024*sw,h0-.020-.018*cos(2*TAU*(u-.02)),.02]);v['turn']=np.array([4,-6*c,-3*sw]);v['spine']=np.array([5+1.2*sin(2*TAU*u),9*c,1.5*sw]);v['head']=np.array([3,0,0]);v['R']=v['R']+[0,.014*sin(2*TAU*u),.05*c];v['Ra']=np.array([0,1,.10+.05*c]);v['L']=v['L']+[0,.012*sin(2*TAU*u+1),-.04*c]
        if not (round_ or g):v['L']=np.array([.30,-.80,.16-.30*c]);v['La']=np.array([0,-.2,1.])
        if g:v['sh']=np.array([0,.055+.012*sin(2*TAU*u),.03]);v['sr']=np.array([2.5*sin(2*TAU*u+.5),1.5*c,1.2*sw])
    C['walk']=(1.05,[(0,{})],walk,True)
    # 1. the spears come down level and go home together
    C['attack']=(1.15,[(0,{}),(.27,dict(hips=(0,-.05,-.10),turn=(0,-24,0),spine=(-4,-20,0),head=(2,0,0),R=(.62,-.12+up,-.16),**aim,**guard,**away,**sh(0,.03,-.03,-4),fL=(W_,.15,.07,8,-8))),(.35,dict(R=(.62,-.10+up,-.22))),(.45,dict(hips=(0,-.13,.20),turn=(6,18,0),spine=(14,18,0),head=(4,0,0),R=(.50,-.02+hi,.74),Ra=(.70,.30+lv,1),Rp=(1,-.2,-.6),**guard,**away,**sh(0,0,.20,3),**lunge())),(.50,dict(R=(.49,-.02+hi,.71))),(.62,dict(hips=(0,-.12,.18),turn=(6,17,0),spine=(13,17,0),R=(.49,-.03+hi,.71),Ra=(.68,.29+lv,1),**guard,**sh(0,0,.19,2),**lunge())),(.84,dict(R=(.46,-.24,.36),Ra=(0,.8,.6),**BACK,**sh(0,.02,.04))),(1,{})],None,False)
    # 2. the shields are driven forward
    C['attack2']=(1.05,[(0,{}),(.28,dict(hips=(0,-.09,-.10),turn=(0,20,0),spine=(4,14,0),head=(4,0,0),**(dict(L=(.24,-.30,.34)) if round_ else {}),Ra=(0,1,-.25),**sh(0,.05,-.07,-7),fL=(W_,.15,.07,8,-8))),(.35,dict(hips=(0,-.09,-.12))),(.44,dict(hips=(0,-.12,.23),turn=(8,-20,0),spine=(14,-16,0),head=(2,0,0),**fwd,**(dict(L=(.10,.02,.92),La=(0,1,.2)) if not (round_ or g) else {}),Ra=(0,1,-.10),**sh(0,.03,.34,9),**lunge())),(.50,dict(**sh(0,.02,.30,5))),(.60,dict(hips=(0,-.11,.20),turn=(7,-18,0),spine=(12,-14,0),**fwd,**sh(0,.02,.31,7),**lunge())),(.83,dict(**BACK,**sh(0,.02,.05))),(1,{})],None,False)
    # 3. over the top of the shields and down
    C['attack3']=(1.20,[(0,{}),(.29,dict(hips=(0,0,-.09),turn=(-3,-20,0),spine=(-12,-14,0),head=(4,0,0),R=(.50,.62,-.10),Ra=(-.60,.16,1),Rp=(1,.2,-.3),**guard,**away,**sh(0,.02,-.02,-3),fL=(W_,.15,.07,8,-8))),(.36,dict(R=(.50,.66,-.16),spine=(-14,-16,0))),(.46,dict(hips=(0,-.13,.20),turn=(8,16,0),spine=(22,16,0),head=(2,0,0),R=(.44,.34,.76),Ra=(.60,-.02,1),Rp=(1,.1,-.3),**guard,**away,**sh(0,0,.18,4),**lunge())),(.51,dict(R=(.44,.37,.74))),(.62,dict(hips=(0,-.12,.18),turn=(8,15,0),spine=(20,15,0),R=(.44,.32,.74),Ra=(.58,-.01,1),Rp=(1,.1,-.3),**guard,**sh(0,0,.17,3),**lunge())),(.84,dict(R=(.46,-.16,.38),Ra=(0,.8,.5),**BACK,**sh(0,.02,.03))),(1,{})],None,False)
    # 4. down behind the shields, then all of them up and through
    C['attack4']=(1.35,[(0,{}),(.28,dict(hips=(0,-.26,-.04),turn=(10,-14,0),spine=(18,-10,0),head=(-4,0,0),R=(.60,-.42,-.10),Ra=(-.42,.55,1),Rp=(1,-.2,-.6),**guard,**away,**sh(0,-.02,-.04,-2),fL=(W_+.03,.12,0,14,0),fR=(W_+.03,-.12,0,28,12))),(.38,dict(hips=(0,-.28,-.06),R=(.60,-.42,-.18))),(.49,dict(hips=(0,-.05,.24),turn=(2,20,0),spine=(4,22,0),head=(2,0,0),R=(.58,.12+up*.7,.76),Ra=(.85,.26,1),Rp=(1,-.2,-.6),**guard,**away,**sh(0,.05,.26,-6),**lunge(1.15))),(.54,dict(R=(.57,.12+up*.7,.73))),(.65,dict(hips=(0,-.06,.22),turn=(2,19,0),spine=(4,20,0),R=(.57,.10+up*.7,.73),Ra=(.82,.25,1),**guard,**sh(0,.04,.24,-4),**lunge(1.15))),(.86,dict(R=(.46,-.22,.38),Ra=(0,.8,.5),**BACK,**sh(0,.02,.04))),(1,{})],None,False)
    # Village Guard: the spears are struck on the ground, the line closes up, and they all go forward at once
    C['cast']=(2.1,[(0,{}),(.12,dict(R=(.46,.10,.36),Ra=(0,1,0),hips=(0,.0,0),spine=(-4,0,0),head=(-4,0,0),**sh(0,.10,.0,-3))),(.18,dict(R=(.46,.12,.36),**sh(0,.11,0,-3))),(.225,dict(R=(.44,-.30,.42),Ra=(0,1,0),hips=(0,-.07,.02),spine=(9,0,0),head=(8,0,0),**sh(0,-.0,.02,2))),(.29,dict(R=(.44,-.27,.42),hips=(0,-.06,.01),spine=(7,0,0))),(.38,dict(hips=(0,-.10,-.12),turn=(0,-24,0),spine=(-2,-22,0),head=(2,0,0),R=(.62,-.10+up,-.22),**aim,**guard,**away,**sh(0,.03,-.06,-5),fL=(W_,.15,.08,8,-8))),(.42,dict(R=(.62,-.09+up,-.26))),(.48,dict(hips=(0,-.16,.27),turn=(8,20,0),spine=(16,20,0),head=(2,0,0),R=(.54,.0+hi*1.15,.72),Ra=(.80,.42+lv,1),Rp=(1,-.2,-.6),**guard,**away,**sh(0,.02,.34,5),**lunge(1.2))),(.52,dict(R=(.53,.0+hi*1.15,.69))),(.70,dict(hips=(0,-.15,.25),turn=(8,19,0),spine=(15,19,0),R=(.53,-.01+hi*1.15,.69),Ra=(.77,.40+lv,1),**guard,**sh(0,.02,.32,4),**lunge(1.2))),(.87,dict(R=(.46,-.24,.38),Ra=(0,.8,.5),**BACK,**sh(0,.02,.05))),(1,{})],None,False)
    a=[1,.6,-.7,.9,-1][i]
    C['hit']=(.50,[(0,{}),(.28,dict(hips=(0,-.05,-.08),turn=(-4,-10*a,-3),spine=(-9,-8*a,-5*a),head=(-6,-8,-6*a),Ra=(.06*a,1,-.16),**sh(0,0,-.08,-7,0,3))),(.55,dict(hips=(0,-.03,-.03),spine=(-3,-3,-2),**sh(0,0,-.02,-2,0,1))),(1,{})],None,False)
    C['hit2']=(.55,[(0,{}),(.28,dict(hips=(.02*a,-.09,-.03),turn=(6,8*a,4*a),spine=(14,8*a,7*a),head=(14,8*a,8*a),Ra=(-.08*a,1,.14),**sh(.02,-.0,-.04,4,4,-4))),(.56,dict(hips=(.01*a,-.04,-.01),spine=(6,3,2),**sh(0,0,0,1,1,-1))),(1,{})],None,False)
    C['salute']=(2.2,[(0,{}),(.24,dict(R=(.46,.02,.38),spine=(-2,0,0),head=(-4,0,0))),(.32,dict(R=(.44,-.28,.42),spine=(3,0,0))),(.50,dict(spine=(15,0,0),head=(30,0,0),turn=(4,0,0),hips=(0,-.02,-.03))),(.72,dict(spine=(15,0,0),head=(30,0,0),turn=(4,0,0),hips=(0,-.02,-.03))),(1,{})],None,False)
    C['display']=(2.8,[(0,{}),(.18,dict(hips=(0,-.05,0),spine=(8,0,0))),(.34,dict(hips=(0,0,0),spine=(-9,0,0),head=(-12,0,0),R=(.48,.52,.26),Ra=(0,1,.05),Rp=(1,-.2,-.3),**sh(0,.12,.02,-4))),(.62,dict(hips=(0,0,0),spine=(-9,0,0),head=(-12,6*a,0),R=(.48,.55,.26),Ra=(0,1,.05),Rp=(1,-.2,-.3),**sh(0,.12,.02,-4))),(.74,dict(R=(.44,-.30,.42),hips=(0,-.06,.01),spine=(8,0,0),head=(6,0,0),**sh(0,0,.02,2))),(1,{})],breathe(1,.5),False)
    beat=[(t,dict(R=(.44,-.26+y,.42),head=(2+y*20,0,0),hips=(0,-.012-.02*(y==0),0),**sh(0,y*.35,.0,0))) for t,y in ((.14,.14),(.20,0),(.36,.14),(.42,0),(.58,.16),(.65,0))]      # three blows of the spear on the ground
    C['taunt']=(2.0,[(0,{}),*beat,(.80,dict(spine=(6,0,0),head=(-2,0,0),hips=(0,-.03,.05))),(1,{})],None,False)
    C['watch']=(3.2,[(0,{}),(.20,dict(turn=(0,-8,0),spine=(2,-10,0),head=(2,-46-4*q,0))),(.42,dict(turn=(0,-8,0),spine=(2,-10,0),head=(0,-48-4*q,0))),(.58,dict(turn=(0,8,0),spine=(2,10,0),head=(2,44+4*q,0))),(.82,dict(turn=(0,8,0),spine=(2,10,0),head=(0,46+4*q,0))),(1,{})],breathe(1,.8),False)
    # they go down one after another, the first man last to let go
    f=[(84,4,4),(80,-14,-16),(82,16,14),(78,-24,-20),(80,22,20)][i];late=[.0,-.03,.02,-.05,.05][i];w=n_(np.array([-.55-.3*a,.012,.8-.25*a]));down=tuple(((eu(f)@eu((0,2,3))).T@w)*[-1,1,1]);side=f[1]*.012
    C['death']=(2.1,[(0,{}),(.12+late*.5,dict(hips=(0,-.05,-.08),turn=(-5,-6*a,-3),spine=(-13,-6*a,-4*a),head=(-12,-8,-4),Ra=(.1*a,1,-.2),**sh(0,0,-.06,-7,0,4))),(.32+late,dict(hips=(0,-.34,.02),turn=(12,4*a,2),spine=(20,4*a,2),head=(18,4,4),R=(.40,-.12,.46),Ra=(.05*a,1,.12),fL=(W_,.10,0,16,0),fR=(W_,-.16,0,24,48),**sh(0,-.0,.05,6,0,-3))),(.46+late,dict(hips=(side*.3,-.45,.06),turn=(26,6*a,4),spine=(24,4*a,4),head=(26,4,6),R=(.44,-.10,.50),Ra=(.25*a,.8,.5),L=(.40,-.40,.50),grip=(.5,),**sh(0,.0,.10,34,2,-6))),
      (.62+late,dict(hips=(side*1.,-.79,.26),turn=f,spine=(0,2,3),head=(76,24*a,6),R=(.60,.30,.10),Ra=down,L=(.66,.25,.15),La=(.6,.1,.8),grip=(0,),**sh(0,.05,.12,86,4,-8))),(.68+late,dict(hips=(side,-.765,.26),turn=(f[0]-3,f[1],f[2]),**sh(0,.07,.12,83,4,-8))),(1,dict(hips=(side,-.785,.26),turn=f,spine=(0,2,3),head=(78,26*a,6),R=(.60,.30,.10),Ra=down,L=(.66,.25,.15),La=(.6,.1,.8),grip=(0,),**sh(0,.05,.12,86,4,-8)))],None,False)
    if i:      # the others follow the first by a breath
        L_=LAG[i]
        for n,(T,ks,e,l) in list(C.items()):
            if n not in ('idle','walk','death'):C[n]=(T,[(t if t in (0,1) else min(t+L_*(.35 if .40<t<.56 else 1.)/T,.985),d) for t,d in ks],e,l)
    return S,C
class Guard(Mover):BASE={**Mover.BASE,'sh':(0,0,0),'sr':(0,0,0)}
# Five spears and one great shield: the first and third men thrust over the top of it, the others past its sides. Where each hand has to be, on the ground they all stand on, drawn back and then sent home.
HANDS={'back':[(-.38,1.56,.02),(-.66,1.30,-.18),(-.04,1.56,-.18),(-.90,1.25,-.42),(.52,1.27,-.44)],'home':[(-.13,1.57,.74),(-.60,1.25,.66),(.23,1.55,.62),(-.84,1.20,.42),(.58,1.22,.42)]}
RISE={'attack':(0,0,-.05),'attack3':(.16,.16,-.34),'attack4':(-.02,-.02,.08),'cast':(0,0,-.03)}      # how much higher drawn back, how much higher sent home, how steep
def clear():
    for i,((S,C),m) in enumerate(zip(LINE,MEN)):
        o=np.array([m[0],0,m[1]]);Y=eu((0,m[2],0));M=MV[i];a,b,w,c=[J[f'arm_R_{k}'] for k in ('01','02','03','collar')];L_=np.linalg.norm(b-a)+np.linalg.norm(w-b);mir=np.array([-1,1,1])
        for n,(up0,up1,dip) in RISE.items():
            T,ks,ex,l=C[n];tb=M.table(ks);new=list(ks)
            for q,kind in zip((5,6,7,8,9) if n=='cast' else (1,2,3,4,5),('back','back','home','home','home')):
                t,k=ks[q];v=tb(t);G,X=M.solve(v);A=G['spine_03'];h=np.array(HANDS[kind][i])+[0,up0 if kind=='back' else up1,(-.04 if q in (2,6) else -.03 if q in (4,8) else 0)];p=Y.T@(h-o)/m[5]
                new[q]=(t,{**k,'R':tuple((A.T@(p-X['arm_R_collar']-A@(a-c))/L_)*mir),'Ra':tuple((A.T@(Y.T@n_(np.array([.0,dip*(.4 if kind=='back' else 1.),1.]))))*mir)})
            C[n]=(T,new,ex,l)
only=sys.argv[2].split(',') if len(sys.argv)>2 else None
if STAR==1:
    S,C=script(0);M=Guard(P,ch,S);run(tag,M,C,only)
else:
    LINE=[script(i) for i in range(len(MEN))];TIGHT=[12,22,20,30,30];MV=[Guard(P,[{**c,'lim':[TIGHT[i]]} for c in ch] if STAR==3 else ch,S) for i,(S,_) in enumerate(LINE)]      # close behind the great shield a robe has no room to swing
    if STAR==3:clear()
    Q=figure(tag);PRE=['','b_','c_','d_','e_'][:len(MEN)];YAW=[eu((0,m[2],0)) for m in MEN];C=LINE[0][1]
    class All:
        J=Q.J
        def clip(s,T,keys,e,l):
            n=next(k for k,v in C.items() if v[1] is keys);fr=None
            for i,(m,pre,Y) in enumerate(zip(MEN,PRE,YAW)):
                c=MV[i].clip(*LINE[i][1][n]);fr=fr or [({'root':np.eye(3)},{'root':np.zeros(3)}) for _ in c['frames']];o=np.array([m[0],0,m[1]])
                spread=np.array([m[0]*.30,0,m[1]*.2-abs(m[0])*.1]) if n=='death' else 0
                for f,((G,X),(A,Z)) in enumerate(zip(c['frames'],fr)):
                    u=f/(len(fr)-1)
                    for b in Q.B:
                        w=b[len(pre):]
                        if b.startswith(pre) and w in KEEP_:
                            A[b]=Y@G[w]@Y.T
                            if w=='hips':Z[b]=o+Y@(X[w]*m[5])+spread*np.clip((u-.3)/.35,0,1)
                            else:p=Q.UP[b];Z[b]=Z[p]+A[p]@(Q.J[b]-Q.J[p])
            if 'shield' in Q.J:
                tb=MV[0].table(LINE[0][1][n][1])
                for f,(A,Z) in enumerate(fr):
                    u=f/(len(fr)-1);v=tb(u);ex=LINE[0][1][n][2]
                    if ex:ex(u,v)
                    A['shield']=eu(v['sr']);foot=np.array([0,-Q.J['shield'][1],0]);h=Z['hips']-Q.J['hips'];Z['shield']=Q.J['shield']+v['sh']+[h[0],0,h[2]*.15]+foot-A['shield']@foot*1.;A['rays']=eu((0,0,2.2*sin(TAU*u)));fall=np.clip((u-.35)/.3,0,1) if n=='death' else 0;Z['rays']=Q.J['rays']+[h[0]*.5,min(0,h[1])*.4-3.1*fall,h[2]*.4]
                if n!='death':      # nobody's hand or robe may come through it: where they reach forward, it goes ahead of them
                    push=[]
                    for A,Z in fr:
                        pt=[(Z['arm_L_03']+A['arm_L_03']@[0,0,0]+[0,0,.10])]
                        for pre in PRE[:3]:
                            for S,m in (('L',1),('R',-1)):
                                b=f'{pre}tail_{S}_1'
                                for x,y,z in ((.07,-.62,.02),(-.10,-.60,.14),(-.10,-.35,.12)):pt.append(Z[b]+A[b]@[m*x,y,z])
                        push.append(max(p[2]-(Z['shield'][2]-.075-.10*min(1,abs(p[0])/.4)**2) if abs(p[0])<.42 else -1 for p in pt))
                    rest=max(push[0],push[-1],0);push=np.maximum(np.array(push)-rest,0)*1.4;print(n,'shield ahead by up to',push.max().round(3),'at rest',round(rest,3));import scipy.ndimage as nd
                    push=nd.gaussian_filter1d(nd.maximum_filter1d(push,5),1.6);push*=np.clip(np.minimum(np.arange(len(push)),np.arange(len(push))[::-1])/3,0,1)
                    for (A,Z),q in zip(fr,push):Z['shield']=Z['shield']+[0,0,q]
            t=np.linspace(0,T,len(fr));rot={}
            for b in Q.B:
                p=Q.UP[b];q=Rt.from_matrix(np.array([(A[p].T if p else np.eye(3))@A[b] for A,Z in fr])).as_quat()
                for i in range(1,len(q)):
                    if q[i]@q[i-1]<0:q[i]*=-1
                rot[b]=q
            return dict(t=t,rot=rot,move=dict(hips=np.array([Z['hips'] for A,Z in fr])),frames=fr)
    run(tag,All(),C,only,slide=[p+'hips' for p in PRE[1:]]+(['shield','rays'] if STAR==3 else []))
