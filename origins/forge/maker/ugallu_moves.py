# How Ugallu moves: python ugallu_moves.py STAR     (after ugallu.py)
# A guard with a lion's temper: he stands very still at his door, and then he is on you. Mane, skirt, tail and storm all come after him.
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from uga_shape import *;from move import *
STAR=int(sys.argv[1]);tag=f'u{STAR}';P=figure(tag);J=P.J;k1,k2,k3=[STAR==i for i in (1,2,3)];sin=np.sin;tau=2*np.pi;A_=np.array;rv=lambda a,x:Rt.from_rotvec(np.radians(a)*n_(np.asarray(x,float))).as_matrix();ss=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
OTHER={**{k+b:('L' if k=='R' else 'R')+b for k in 'RL' for b in ('','a','e','p','g')},'fR':'fL','fL':'fR'}
def upright(R,k):      # a cloud keeps its own level: it only takes part of the lean of whoever wears it
    from scipy.spatial.transform import Rotation as Q
    return Q.from_rotvec(Q.from_matrix(R).as_rotvec()*k).as_matrix()
class Storm(Mover):      # tail (swing, lift, how far the wave runs), the wave's place, ears laid back, the storm's stirring and how far it has sunk
    BASE={**Mover.BASE,'tail':(0,0,6),'wave':(0,),'ear':(0,),'gust':(1,),'sink':(0,)}
    def solve(s,v):
        if k1:      # his dagger is in the other hand
            v={OTHER.get(k,k):np.array(q,float) for k,q in v.items()};v['hips'][0]*=-1
            for k in ('turn','spine','head'):v[k][1:]*=-1
            v['tail'][0]*=-1
        G,X=super().solve(v);J=s.J;w=tau*float(v['wave'][0])
        def put(n,R):X[n]=X[s.UP[n]]+G[s.UP[n]]@(J[n]-J[s.UP[n]]);G[n]=R
        a,b,c=[float(x) for x in v['tail']]
        for i in range(5):r=G[s.UP[f'tail_{i+1}']];put(f'tail_{i+1}',r@rv((a*.35+c*(.5+.35*i)*sin(w-.75*i)),[0,1,0])@rv(b*(.5 if i<2 else .15)+c*.35*sin(w-.75*i+1.),[1,0,0]))
        if k3:
            g=float(v['gust'][0]);d=float(v['sink'][0]);e=float(v['ear'][0])
            for q,m in (('L',1),('R',-1)):put('ear_'+q,G['head']@rv(-e*.9,[1,0,0])@rv(-m*e*.35,[0,0,1]))
            for i,(ax,am) in enumerate((([0,.3,1],2.2),([.3,1,.4],4.),([.5,1,.2],4.6),([.2,.3,1],3.4))):n=f'storm_{i+1}';put(n,(upright(G[s.UP[n]],.35) if i in (0,3) else G[s.UP[n]])@rv(am*g*sin(w-.9*i),ax)@rv(am*.6*g*sin(w-1.3*i+2),[1,.2,0]))
            if d>0:
                for i in range(4):X[f'storm_{i+1}']=X[f'storm_{i+1}']-[0,d*(1+.12*i),0]
        return G,X
LEGS=[(f'leg_{s}_01',f'leg_{s}_02',.108) for s in 'LR'];BACK=[('hips','spine_02',.135),('spine_02','neck_01',.145)];ch=[]
for i,an in enumerate(KA):
    b=J[f'kilt_{i}'];d=A_([sin(an),0,np.cos(an)]);ch.append({'with':('leg_L_01','leg_R_01',float(np.clip(.5+1.2*sin(an),0,1)),.92 if np.cos(an)>-.2 else .55)}|dict(bones=[f'kilt_{i}'],tip=d*[.27,0,.21]+[0,.62,0],k=(130,),c=9,g=5,r=.012,lim=(38,),hit=LEGS))
cc=J['mane_2'];ch.append(dict(bones=['mane_1','mane_2'],tip=cc+[0,-.20,-.06],k=(120,70),c=8,g=4,r=.05,lim=(26,34),hit=BACK))
if STAR>1:ch.append(dict(bones=['stream_1','stream_2'],tip=J['stream_2']+[.26,.02,-.05],k=(110,60),c=6,g=2,r=.03,lim=(26,34)));ch.append({'with':('leg_L_01','leg_R_01',.5,.9)}|dict(bones=['panel'],tip=[0,.52,.25],k=(90,),c=6,g=7,r=.02,lim=(44,),hit=LEGS))
low=dict(L=(.40,-.80,.16),La=(.30,-.72,.55),Le=(0,-.3,.6),Lp=(.8,-.4,-.8)) if k2 else dict(L=(.46,-.74,.24),La=(.2,.5,1),Le=(.3,-1,.3),Lp=(.8,-.4,-.8),Lg=(.32,)) if k3 else dict(L=(.40,-.82,.10),La=(.1,.2,1),Le=(.3,-1,.1),Lp=(.7,-.4,-.9),Lg=(.9,))
S=dict(hips=(0,-.022,0),turn=(0,-6,0),spine=(2,-2,0),head=(3,2,0),R=(.50,-.62,.36),Ra=(.62,.62,.42),Re=(.4,-.3,.8),Rp=(.7,-.5,-.7),fL=(.175,.05,0,14,0),fR=(.175,-.06,0,18,0),**low)
if k1:S.update(R=(.44,-.76,.22),Ra=(.78,-.30,.52))
if k3:S.update(R=(.60,-.56,.36),Ra=(.40,.80,.06),Re=(.3,0,1))
Mv=Storm(P,ch,S);C={};FT=dict(fL=(.175,.05,0,14,0),fR=(.175,-.06,0,18,0))
def waves(n,k=1.):
    def f(u,v):v['wave']=A_([u*n]);b=sin(tau*u*n*(2 if k>1.5 else 1))
    return f
def live(n=1,br=2,k=1.):
    def f(u,v):v['wave']=A_([u*n]);b=sin(tau*u*br);v['hips'][1]+=.006*b*k;v['spine'][0]-=1.8*b*k;v['R'][1]+=.020*b*k;v['L'][1]+=.018*sin(tau*u*br-.5)*k;v['head'][0]+=.9*sin(tau*u*br+.8)*k
    return f
Q=lambda *k:{q:S[q] for q in k}
C['idle']=(5.0,[(0,{}),(.16,{}),(.28,dict(head=(5,-26,-3),turn=(0,-10,0),hips=(-.016,-.024,0),tail=(-14,0,8))),(.44,dict(head=(6,-24,-3),turn=(0,-10,0),hips=(-.016,-.024,0),ear=(8,))),(.52,dict(jaw=(0,))),(.60,dict(head=(-3,18,3),turn=(0,-2,0),hips=(.016,-.020,0),jaw=(5,),ear=(24,),tail=(12,4,8))),(.70,dict(jaw=(6,),head=(-4,20,3))),(.80,dict(head=(1,14,2),turn=(0,-2,0),hips=(.016,-.020,0),jaw=(0,),ear=(0,))),(1,Q('head','turn','hips'))],live(2,2),True)
def prowl(u,v):      # long, low strides on the toes of an eagle
    st,duty=.66,.56
    for q,ph in (('L',0.),('R',.5)):
        t=(u+ph)%1
        if t<duty:k=t/duty;v['f'+q]=A_([.125,st*(.5-k)+.02,0,8,-12*max(0,1-k/.18)+34*max(0,(k-.60)/.40)**1.5])
        else:k=(t-duty)/(1-duty);e=k*k*(3-2*k);v['f'+q]=A_([.125,st*(e-.5)+.02,.13*sin(np.pi*k)**1.1+.012*(1-k),8,34*(1-k)**1.5-12*max(0,(k-.6)/.4)])
    c=np.cos(tau*u);v['wave']=A_([u]);v['hips']=A_([.020*np.cos(tau*(u-.29)),-.055-.018*np.cos(2*tau*(u-.02)),.02]);v['turn']=A_([5,-8*c,-3*np.cos(tau*(u-.29))]);v['spine']=A_([9+1.5*sin(2*tau*u),12*c,2*np.cos(tau*(u-.29))]);v['head']=A_([3+1.2*sin(2*tau*u+1),0,0])
    v['L']=A_([.34,-.76,.18-.26*c]);v['R']=A_([.42,-.62,.30+.20*c]);v['tail']=A_([0,-6,9])
    if k2:v['La']=A_([.25,-.55,.75])
    if not k3:v['Ra']=A_([.45,.25,.85])
C['walk']=(.96,[(0,{})],prowl,True)
back=dict(fL=(.175,.16,.03,10,0),fR=(.175,-.09,0,22,4))
ROAR=dict(jaw=(22,),ear=(40,))
# a stab from over his shoulder, point down
C['attack']=(1.0,[(0,{}),(.28,dict(hips=(-.02,-.03,-.08),turn=(-4,-34,-2),spine=(-13,-24,-6),R=(.55,.60,-.12),Ra=(.0,-.35,1),Re=(0,-1,-.3),Rp=(1,.1,-.4),L=(.12,-.22,.66),fL=(.16,.16,.06,8,-10),head=(2,4,0),tail=(-20,10,5),jaw=(8,),ear=(20,))),(.35,dict(R=(.54,.64,-.12))),
 (.44,dict(hips=(.03,-.13,.15),turn=(9,18,0),spine=(28,24,4),R=(.05,.02,.95),Ra=(-.12,-.85,.62),Re=(0,-.6,-.9),Rp=(1,.4,-.3),L=(.52,-.62,-.12),fL=(.17,.36,0,6,0),fR=(.175,-.16,0,34,28),head=(6,0,0),tail=(16,-10,5),**ROAR)),(.53,dict(hips=(.03,-.18,.17),turn=(13,24,0),spine=(36,30,6),R=(-.16,-.50,.80),Ra=(-.20,-.92,.35),Re=(0,-.35,-1),head=(4,0,0))),(.66,dict(hips=(.03,-.17,.16),turn=(12,22,0),spine=(32,27,5),R=(-.14,-.50,.78),fL=(.17,.36,0,6,0),fR=(.175,-.16,0,34,24))),(.84,dict(back,jaw=(0,),ear=(0,))),(1,{})],waves(1),False)
# drawn across, from far out on his right to far out on his left
C['attack2']=(1.0,[(0,{}),(.28,dict(hips=(-.03,-.07,-.06),turn=(0,-48,0),spine=(5,-38,-4),R=(.86,-.02,-.22),Ra=(.85,.25,-.45),Re=(.4,0,.9),Rp=(.2,-.5,-1),L=(.0,-.24,.60),head=(2,-4,0),tail=(-26,0,5),ear=(20,))),(.43,dict(hips=(.03,-.13,.13),turn=(5,16,0),spine=(16,24,2),R=(.20,-.14,.93),Ra=(.15,.08,1),Re=(-1,0,.1),Rp=(1,-.2,-.2),L=(.62,-.46,-.08),fL=(.18,.32,0,2,0),fR=(.175,-.16,0,36,26),head=(4,0,0),tail=(20,0,5),**ROAR)),
 (.52,dict(hips=(.04,-.13,.12),turn=(5,40,0),spine=(14,46,2),R=(-.60,-.10,.56),Ra=(-.95,.15,.05),Re=(-.2,0,-1),head=(3,8,0))),(.66,dict(hips=(.04,-.12,.11),turn=(5,36,0),spine=(12,40,2),R=(-.58,-.18,.54),Ra=(-.92,.2,.1),Re=(-.2,0,-1),fL=(.18,.32,0,2,0),fR=(.175,-.16,0,36,20))),(.85,dict(back,R=(.05,-.36,.55),Ra=(-.1,.7,.6),Re=(-.2,0,.8),jaw=(0,),ear=(0,))),(1,{})],waves(1),False)
# the other hand: a fist at one star, the mace at two, a claw of storm at three
hv=dict(La=(.05,.75,-.65),Le=(0,.7,.75)) if k2 else dict(La=(.3,1,.2),Le=(.2,.9,.5),Lg=(.15 if k3 else 1,));hd=dict(La=(-.15,-.35,.95),Le=(0,-.95,-.35)) if k2 else dict(La=(.9,.3,.2),Le=(-.3,-.7,.7),Lg=(.30 if k3 else 1,))
C['attack3']=(1.06,[(0,{}),(.31,dict(hips=(.02,-.02,-.08),turn=(-3,34,2),spine=(-11,28,6),L=(.56,.62,-.16),Lp=(1,.1,-.4),R=(.24,-.30,.52),fR=(.16,.10,.05,8,-8),fL=(.175,-.08,0,22,0),head=(2,-4,0),tail=(22,8,5),ear=(20,),**hv)),(.38,dict(L=(.55,.66,-.16))),
 (.46,dict(hips=(-.03,-.14,.14),turn=(8,-18,0),spine=(26,-26,-4),L=(.06,-.06,.95),Lp=(1,.3,-.3),R=(.55,-.55,-.08),fR=(.17,.30,0,6,0),fL=(.175,-.16,0,30,28),head=(6,0,0),tail=(-18,-10,5),**hd,**ROAR)),(.55,dict(hips=(-.03,-.18,.15),turn=(12,-26,0),spine=(33,-34,-6),L=(-.24,-.56,.72),La=(-.45,-.75,.5) if k2 else (.9,-.2,.2),Le=(-.2,-.6,-.75) if k2 else (-.5,-.8,0))),(.68,dict(hips=(-.03,-.17,.14),turn=(11,-24,0),spine=(30,-31,-5),L=(-.22,-.56,.70),fR=(.17,.30,0,6,0),fL=(.175,-.16,0,30,24))),(.86,dict(fR=(.175,.08,.03,12,0),fL=(.175,-.02,0,18,4),jaw=(0,),ear=(0,))),(1,{})],waves(1),False)
# a low lunge, straight in
C['attack4']=(1.04,[(0,{}),(.30,dict(hips=(-.01,-.14,-.12),turn=(6,-30,0),spine=(18,-22,-2),R=(.50,-.44,-.30),Ra=(.05,.12,1),Re=(0,-1,.1),Rp=(.5,.2,-1),L=(.10,-.10,.72),fL=(.16,.12,.05,6,-8),head=(-6,4,0),tail=(-10,18,5),ear=(30,))),(.43,dict(hips=(.02,-.20,.24),turn=(12,28,0),spine=(20,32,0),R=(.06,.08,.995),Ra=(-.06,.10,1),Re=(0,-1,.1),Rp=(.8,-.5,0),L=(.60,-.42,-.32),fL=(.16,.48,0,4,0),fR=(.18,-.22,0,40,40),head=(-4,0,0),tail=(8,-16,5),**ROAR)),(.55,dict(hips=(.02,-.20,.235),spine=(19,31,0),R=(.06,.06,.985),Ra=(-.06,.16,1))),(.66,dict(hips=(.02,-.19,.21),turn=(11,24,0),fL=(.16,.48,0,4,0),fR=(.18,-.22,0,40,38),R=(.12,-.02,.92))),(.86,dict(back,jaw=(0,),ear=(0,))),(1,{})],waves(1),False)
# Great Storm-beast: he sinks, gathers, is gone in one bound with the dagger over his head, and comes down behind them on the point of it
UP=dict(R=(.22,.90,.10),Ra=(-.05,-.30,1),Re=(0,-1,-.3),Rp=(1,.2,-.3),L=(.60,.45,.42),La=(.2,.9,.3) if k2 else (.3,1,.2),Le=(.1,.4,.9),Lg=(1 if k2 else .15,))
C['cast']=(1.75,[(0,{}),(.17,dict(hips=(0,-.30,-.06),turn=(16,-14,0),spine=(26,-10,0),head=(-20,6,0),R=(.55,-.40,-.34),Ra=(.2,-.2,-1),Rp=(.4,.4,-1),L=(.50,-.40,-.30),fL=(.20,.10,0,14,14),fR=(.20,-.10,0,18,26),tail=(0,24,8),ear=(44,),gust=(2.5,))),(.23,dict(hips=(0,-.32,-.05),jaw=(4,))),
 (.31,dict(UP,hips=(0,.34,.10),turn=(4,-8,0),spine=(-16,-10,0),head=(-6,0,0),fL=(.17,.20,.42,12,30),fR=(.18,-.26,.22,16,58),grip=(.55,),tail=(0,-22,8),jaw=(26,),gust=(3,))),(.40,dict(UP,hips=(0,.46,.12),turn=(8,-6,0),spine=(-19,-12,0),head=(2,0,0),R=(.22,.94,.02),fL=(.17,.26,.56,12,20),fR=(.18,-.24,.40,16,56),grip=(.55,))),
 (.49,dict(hips=(.0,-.26,.16),turn=(14,14,0),spine=(38,18,2),head=(6,0,0),R=(.04,-.22,.92),Ra=(-.08,-.98,.20),Re=(0,-.2,-1),Rp=(1,.4,-.2),L=(.70,-.20,-.20),La=(.4,.6,-.4),Le=(.5,-.3,.7),fL=(.20,.32,0,8,0),fR=(.21,-.20,0,30,40),grip=(1,),tail=(0,30,5),jaw=(30,),gust=(3,))),(.56,dict(hips=(.0,-.34,.16),turn=(17,16,0),spine=(46,20,2),R=(.02,-.44,.84),head=(2,0,0))),(.70,dict(hips=(.0,-.31,.14),turn=(15,14,0),spine=(41,18,2),R=(.03,-.42,.84),Ra=(-.08,-.98,.20),fL=(.20,.32,0,8,0),fR=(.21,-.20,0,30,36),jaw=(24,),head=(-14,0,0),gust=(2,))),(.88,dict(back,jaw=(0,),ear=(0,),gust=(1,))),(1,{})],waves(2),False)
C['hit']=(.47,[(0,{}),(.28,dict(hips=(0,-.07,-.09),turn=(-6,-24,-4),spine=(-16,-14,-8),head=(-14,-10,-6),R=(.62,-.44,.22),L=(.55,-.40,.24),jaw=(16,),ear=(40,),tail=(20,14,5))),(.55,dict(hips=(0,-.06,-.06),spine=(-7,-10,-4),head=(-4,-4,-2))),(1,{})],waves(1),False)
C['hit2']=(.53,[(0,{}),(.28,dict(hips=(.02,-.10,-.05),turn=(8,8,6),spine=(24,16,10),head=(18,12,8),R=(.36,-.62,.34),L=(.30,-.60,.36),jaw=(10,),ear=(40,),tail=(-20,-10,5))),(.55,dict(hips=(.01,-.07,-.03),spine=(13,6,4),head=(8,4,3))),(1,{})],waves(1),False)
C['salute']=(2.1,[(0,{}),(.24,dict(hips=(0,-.005,0),turn=(0,0,0),spine=(-5,0,0),head=(-4,0,0),R=(-.20,-.20,.54),Ra=(.10,1,.10),Re=(0,0,1),Rp=(1,-.4,-.2),L=(.34,-.86,.06),fL=(.14,.02,0,12,0),fR=(.14,-.02,0,14,0))),(.44,dict(spine=(15,0,0),head=(18,0,0),hips=(0,-.012,-.03),ear=(16,),R=(-.20,-.20,.54))),(.60,dict(spine=(15,0,0),head=(18,0,0),hips=(0,-.012,-.03))),(.78,dict(spine=(-4,0,0),head=(-3,0,0),turn=(0,-2,0),hips=(0,-.01,0),R=(-.16,-.24,.54),Ra=(.10,1,.10),ear=(0,),fL=(.14,.02,0,12,0),fR=(.14,-.02,0,14,0))),(1,{})],waves(1),False)
C['display']=(2.8,[(0,{}),(.18,dict(hips=(0,-.10,.0),turn=(6,0,0),spine=(18,0,0),head=(16,0,0),R=(.46,-.60,.30),L=(.46,-.60,.30),gust=(2,))),(.32,dict(hips=(0,.0,.02),turn=(-4,4,0),spine=(-17,6,0),head=(-22,0,0),R=(.52,.78,.16),Ra=(.30,1,.0),Re=(0,0,1),Rp=(1,0,-.3),L=(.74,.42,.20),La=(.5,.9,.1),Le=(.2,.2,1),Lp=(1,-.2,-.4),jaw=(34,),ear=(48,),fL=(.20,.12,0,14,0),fR=(.20,-.12,0,24,0),tail=(0,22,14),gust=(3,))),(.50,dict(spine=(-18,-8,0),head=(-23,-12,0),jaw=(36,),R=(.54,.80,.12))),(.66,dict(spine=(-17,8,0),head=(-22,12,0),jaw=(34,),R=(.52,.78,.14),L=(.74,.44,.20),hips=(0,.0,.02),fL=(.20,.12,0,14,0),fR=(.20,-.12,0,24,0),gust=(3,))),(.82,dict(jaw=(0,),ear=(0,),gust=(1,),spine=(0,0,0),head=(0,0,0))),(1,{})],waves(3),False)
# he draws the flat of the dagger under his own chin, and shows his teeth
C['taunt']=(2.0,[(0,{}),(.18,dict(R=(-.10,-.02,.80),Ra=(.0,.15,1),Re=(0,1,0),turn=(2,-20,0),spine=(6,-12,0),head=(2,0,0),hips=(0,-.05,.05))),(.32,dict(R=(-.10,.0,.82),head=(-4,0,0),jaw=(10,))),(.44,dict(R=(-.06,.18,.40),Ra=(-1,.10,.10),Re=(0,1,.2),Rp=(1,-.1,.1),spine=(-4,-4,0),head=(-14,-8,-4),turn=(0,-10,0),hips=(0,-.03,0))),(.60,dict(R=(.26,.20,.40),Ra=(-1,.12,.10),Re=(0,1,.2),head=(-14,10,4),spine=(-4,4,0))),(.70,dict(R=(.60,-.10,.40),Ra=(.2,.8,.6),head=(4,4,0),jaw=(26,),ear=(44,))),(.82,dict(head=(6,2,0),jaw=(24,),ear=(44,))),(.92,dict(jaw=(0,))),(1,{})],waves(2),False)
C['watch']=(3.1,[(0,{}),(.18,dict(hips=(-.03,-.022,0),turn=(0,-18,0),spine=(2,-12,0),head=(0,-42,-3),ear=(-6,))),(.38,dict(hips=(-.03,-.022,0),turn=(0,-18,0),spine=(2,-12,0),head=(2,-44,-3),ear=(10,))),(.58,dict(hips=(.03,-.022,0),turn=(0,6,0),spine=(2,12,0),head=(-2,40,3),ear=(-6,))),(.78,dict(hips=(.03,-.022,0),turn=(0,6,0),spine=(2,12,0),head=(0,42,3),jaw=(8,))),(1,{})],live(2,1,.8),False)
# down on one knee, a last reach upward, and on his face; the storm goes out of him into the ground
def ebb(u,v):v['wave']=A_([u*2]);v['sink']=A_([3.3*ss(u,.34,.74)**1.5])
C['death']=(1.9,[(0,{}),(.10,dict(hips=(0,-.05,-.10),turn=(-6,-20,-3),spine=(-18,-8,-6),head=(-20,-6,-4),R=(.60,-.36,.20),L=(.55,-.25,.32),jaw=(26,),ear=(40,),tail=(10,14,8),gust=(3,))),
 (.30,dict(hips=(0,-.40,-.05),turn=(8,-8,0),spine=(20,4,2),head=(16,0,0),R=(.34,-.52,.58),Ra=(.2,-.7,.5),L=(.24,-.55,.50),Lg=(.8,),fL=(.17,.24,0,8,0),fR=(.17,-.32,0,16,62),jaw=(4,))),(.45,dict(hips=(0,-.35,-.03),turn=(2,-6,0),spine=(-2,4,0),head=(-14,6,0),R=(.40,-.50,.54),L=(.20,.10,.84),La=(.2,1,.3),Le=(0,.4,1),Lg=(.7 if k2 else .1,),fL=(.17,.24,0,8,0),fR=(.17,-.32,0,16,58),jaw=(20,),grip=(1,))),
 (.56,dict(hips=(.01,-.46,.05),turn=(26,-2,-4),spine=(22,4,-6),head=(26,4,0),R=(.52,-.24,.56),L=(.44,-.05,.66),grip=(.75,),jaw=(6,))),(.72,dict(hips=(.02,-.81,.20),turn=(82,6,-6),spine=(-2,2,-4),head=(70,40,-4),R=(.80,.28,.10),Ra=(.75,.62,-.05),Re=(0,.3,.6),L=(.68,.46,.05),La=(.5,.85,0),Le=(0,.3,.6),Lg=(.6 if k2 else .15,),grip=(0,),tail=(20,-30,3),ear=(50,))),
 (.78,dict(hips=(.02,-.795,.21),turn=(84,6,-5),spine=(-3,2,-3),head=(72,44,-4),grip=(0,))),(1,dict(hips=(.02,-.815,.21),turn=(85,6,-5),spine=(1,2,-3),head=(78,48,-4),R=(.80,.27,.06),L=(.68,.46,.03),Lg=(.6 if k2 else .1,),jaw=(3,),grip=(0,),tail=(16,-34,0),ear=(54,)))],ebb,False)
if __name__=='__main__':run(tag,Mv,C,sys.argv[2].split(',') if len(sys.argv)>2 else None,slide=tuple(f'storm_{i}' for i in range(1,5)) if k3 else (),up=Mv.UP)
