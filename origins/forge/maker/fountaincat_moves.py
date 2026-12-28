# How the Fountain Leopard moves: low, long and silent, and then all at once. python fountaincat_moves.py STAR [clip,clip]
#   lash (up, side)  the root of his tail in degrees; the rest follows on springs.   run  how freely the water runs: 1 as he stands, 0 when it has stopped
# At two stars the falling water is seven joints standing free of him. Each is put where his mouth was when that drop left it, so the stream trails when he turns.
import sys,os,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from prowl import *
from leopard import MOUTH as M_,TALL
from snarl import Fierce
MOUTH=TALL(Fierce(12.,.40).mouth if '2' in sys.argv[1] else M_)
STAR=int(sys.argv[1]);tag=f'w{STAR}';P=figure(tag);J=P.J;S_=np.sin;tau=2*np.pi;ease=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));FALL=[b for b in P.B if b.startswith('fall_')];OPEN={1:22,2:24,3:26}[STAR]
class Cat(Prowler):
    BASE=dict(Prowler.BASE,lash=(0,0),run=(1,),pace=(0,))
    def solve(s,v):
        G,X=super().solve(v);a,b=v['lash'];G['tail_1']=G['hips']@Rt.from_rotvec([0,np.radians(b),0]).as_matrix()@rx(a);X['tail_1']=X['hips']+G['hips']@(J['tail_1']-J['hips']);s.water.append((float(v['run'][0]),float(v['pace'][0])));return G,X
    def clip(s,*a,**k):s.water=[];return super().clip(*a,**k)
    def hang(s,fr,dt,loop):
        super().hang(fr,dt,loop)
        if not FALL:return
        M=np.array([X['jaw']+G['jaw']@(MOUTH-J['jaw']) for G,X in fr]);n=len(fr);N=len(FALL)-1
        for i,(G,X) in enumerate(fr):
            run,pace=s.water[i]
            for k,b in enumerate(FALL):
                late=np.sqrt(max(0,2*(MOUTH[1]-J[b][1])/9.8));q=i-late/dt;q=q%(n-1) if loop else max(0,q);m=M[int(q)]*(1-q%1)+M[min(n-1,int(q)+1)]*(q%1);o=m-M[i];o[[0,2]]*=.26/max(.26,np.hypot(o[0],o[2]));o[1]=min(0,o[1]);d=M[i]+o-MOUTH      # never far from his mouth, and never above it
                X[b]=J[b]+[d[0],d[1]*(1-k/N)-1.75*(1-run),d[2]-pace*late];G[b]=np.eye(3)
            X['splash']=np.array([X[b][0],J['splash'][1]-.16*(1-ease(run,.35,.8)),X[b][2]+.01]);G['splash']=np.eye(3)
Mv=Cat(P,[dict(bones=[f'tail_{i}' for i in range(2,6)],tip=tuple(TALL((0,.50,-1.60))),k=[360,260,190,150],c=9,g=.5,lim=[34,42,50,58],hit=[('hind_L_2','hind_L_3',.08),('hind_R_2','hind_R_3',.08)],r=.04)],
  dict(head=(3,0,0),jaw=(OPEN,),lash=(4,0),FR=(0,.05,0,0),FL=(0,-.05,0,0),HR=(0,-.06,0,0),HL=(0,.05,0,0)))
LASH=lambda n,a:lambda u,v:v.__setitem__('lash',v['lash']+[3*S_(2*tau*u*n),a*S_(tau*u*n)])
def breathe(n=2,lash=(2,12)):
    def f(u,v):w=S_(tau*u*n);v['hips']=v['hips']+[0,-.004*(1+w),0];v['spine']=v['spine']+[1.1*w,0,0];v['jaw']=v['jaw']+1.5*w;LASH(*lash)(u,v)
    return f
def walk(u,v):      # a prowl: shoulders high, head low and still, each hind paw set where the fore paw was
    duty=.62;st=.46
    for L,ph in (('HL',0),('FL',.25),('HR',.5),('FR',.75)):
        x=(u-ph)%1;y=np.zeros(4)
        if x<duty:q=x/duty;y[1]=st*(.5-q);y[3]=12*ease(q,.7,1)
        else:q=(x-duty)/(1-duty);e=q*q*(3-2*q);y[1]=st*(e-.5);y[2]=(.115 if L[0]=='F' else .085)*np.sin(np.pi*q)**1.2;y[3]=(42 if L[0]=='F' else 26)*np.sin(np.pi*min(1,q*1.12))*(1-q)
        y[0]=-.055;v[L]=y
    v['hips']=np.array([.014*S_(tau*(u+.05)),-.060+.010*np.cos(2*tau*u),0]);v['turn']=np.array([1.2*S_(2*tau*u),5*S_(tau*(u-.1)),3.2*S_(tau*(u+.02))]);v['spine']=np.array([2+1.4*S_(2*tau*u+1.),-9*S_(tau*(u-.1)),-5*S_(tau*(u+.02))]);v['head']=np.array([6+1.6*S_(2*tau*u+.6),-1.5*S_(tau*u),0]);v['jaw']=np.array([OPEN-6+2*S_(2*tau*u)]);v['lash']=np.array([6+4*S_(2*tau*u),15*S_(tau*u)]);v['pace']=np.array([.45])
K=dict;C={}
C['idle']=(5.4,[(0,{}),(.18,K(head=(5,-13,-2))),(.34,K(head=(4,-15,-2),spine=(0,-3,0))),(.52,K(head=(1,12,3),hips=(.01,0,0))),(.70,K(head=(2,14,3),spine=(0,3,0))),(.86,K(head=(3,3,0))),(1,{})],breathe(2,(2,16)),True)
C['walk']=(.95,[(0,{}),(1,{})],walk,True)
SW=lambda a,b,o:(1.0,[(0,{}),(.20,K(hips=(0,-.09,-.14),turn=(-2,-3*a,0),spine=(-2,-14*a,-6*a),head=(0,-14*a,-6*a),jaw=(12,),lash=(-4,-14*a),**{b:(.14,-.04,.34,46)})),(.34,K(hips=(0,.0,.03),turn=(-7,2*a,0),spine=(-4,-16*a,-8*a),head=(-2,-14*a,-8*a),jaw=(34,),**{b:(.30,.20,.62,6)})),
   (.43,K(hips=(0,-.05,.21),turn=(3,3*a,0),spine=(7,17*a,8*a),head=(10,12*a,6*a),jaw=(38,),lash=(16,16*a),**{b:(-.20,.46,.24,-18),o:(0,.05,0,0)})),(.54,K(hips=(0,-.08,.18),turn=(3,3*a,0),spine=(7,20*a,8*a),head=(10,16*a,5*a),jaw=(24,),**{b:(-.32,.28,.03,0),o:(0,.05,0,0)})),(.76,K(hips=(0,-.04,.05),spine=(1,5*a,1*a),head=(5,2*a,0),**{b:(-.08,.14,.08,18)})),(1,{})],LASH(2,6),False)
C['attack']=SW(1,'FR','FL');C['attack2']=SW(-1,'FL','FR')
C['attack3']=(1.0,[(0,{}),(.22,K(hips=(0,-.14,-.20),turn=(4,0,0),spine=(3,-4,0),head=(4,-6,6),jaw=(14,),lash=(-8,0))),(.38,K(hips=(0,-.03,.18),turn=(-5,0,0),spine=(-2,6,-6),head=(-12,8,-16),jaw=(48,),lash=(20,0),FL=(0,.24,.08,12),FR=(0,.28,.12,12))),(.46,K(hips=(0,-.08,.28),turn=(3,0,0),spine=(8,6,-6),head=(14,8,-18),jaw=(3,),FL=(0,.32,0,0),FR=(0,.30,0,0))),(.55,K(hips=(0,-.08,.20),spine=(6,-9,6),head=(12,-18,14),jaw=(3,),FL=(0,.32,0,0),FR=(0,.30,0,0))),(.64,K(hips=(0,-.06,.13),spine=(4,8,-3),head=(10,14,-8),jaw=(6,),FL=(0,.26,0,0),FR=(0,.26,0,0))),(.82,K(FL=(0,.06,.06,14),FR=(0,.14,0,0))),(1,{})],LASH(3,8),False)
C['attack4']=(1.25,[(0,{}),(.18,K(hips=(0,-.20,-.16),turn=(3,0,0),spine=(4,0,0),head=(0,0,0),jaw=(12,),lash=(-10,0))),(.36,K(hips=(0,.10,-.02),turn=(-34,0,0),spine=(-13,0,0),head=(-14,0,0),jaw=(40,),FR=(.10,.26,.86,40),FL=(.10,.16,.78,46),lash=(26,0))),(.43,K(hips=(0,.12,.06),turn=(-32,0,0),spine=(-12,0,0),head=(-8,0,0),jaw=(46,),FR=(.12,.38,.92,14),FL=(.12,.30,.88,18),lash=(30,0))),(.54,K(hips=(0,-.12,.18),turn=(6,0,0),spine=(10,0,0),head=(16,0,0),jaw=(28,),FR=(.0,.36,0,0),FL=(.0,.32,0,0),lash=(24,0))),(.66,K(hips=(0,-.13,.15),turn=(5,0,0),spine=(8,0,0),head=(12,0,0),FR=(.0,.36,0,0),FL=(.0,.32,0,0))),(.84,K(FR=(0,.16,.06,14),FL=(0,.08,0,0))),(1,{})],LASH(2,8),False)
# From Still Water: down until his belly is at the pool, a long wait, and then the spring
C['cast']=(1.6,[(0,{}),(.16,K(hips=(0,-.33,-.14),turn=(1,0,0),spine=(3,0,0),head=(-4,0,0),jaw=(8,),lash=(-12,0),FR=(.03,.08,0,0),FL=(.03,.02,0,0))),(.28,K(hips=(.02,-.36,-.17),turn=(1,3,2),spine=(3,-3,-2),head=(-7,0,0),jaw=(6,),lash=(-10,18),FR=(.03,.08,0,0),FL=(.03,.02,0,0))),(.33,K(hips=(-.02,-.36,-.17),turn=(1,-3,-2),spine=(3,3,2),head=(-7,0,0),jaw=(8,),lash=(-10,-18),FR=(.03,.08,0,0),FL=(.03,.02,0,0))),
   (.43,K(hips=(0,.34,.16),turn=(-26,0,0),spine=(-9,0,0),head=(-14,0,0),jaw=(40,),lash=(34,0),FR=(.05,.36,.56,24),FL=(.05,.28,.50,30),HR=(0,-.26,.10,46),HL=(0,-.20,.08,46),grip=(.3,))),(.52,K(hips=(0,.52,.24),turn=(-4,0,0),spine=(0,0,0),head=(-2,0,0),jaw=(48,),lash=(30,0),FR=(.08,.44,.20,0),FL=(.08,.38,.18,0),HR=(0,-.20,.06,40),HL=(0,-.14,.06,40),grip=(0,))),
   (.60,K(hips=(0,.24,.22),turn=(16,0,0),spine=(7,0,0),head=(8,0,0),jaw=(48,),lash=(10,0),FR=(.03,.34,.06,-6),FL=(.03,.30,.06,-6),HR=(0,.16,.22,16),HL=(0,.20,.22,16),grip=(.4,))),(.67,K(hips=(0,-.20,.16),turn=(4,0,0),spine=(10,0,0),head=(18,0,0),jaw=(10,),lash=(26,0),FR=(.05,.26,0,0),FL=(.05,.24,0,0),HR=(.02,.10,0,0),HL=(.02,.12,0,0),grip=(1,))),(.75,K(hips=(0,-.19,.14),turn=(4,0,0),spine=(8,-6,0),head=(14,-10,8),jaw=(14,),FR=(.05,.26,0,0),FL=(.05,.24,0,0),HR=(.02,.10,0,0),HL=(.02,.12,0,0))),(.88,K(hips=(0,-.05,.03),head=(-4,0,0),jaw=(34,),FR=(0,.14,.05,14),FL=(0,.04,0,0),HR=(0,0,.04,12))),(1,{})],LASH(2,3),False)
C['hit']=(.5,[(0,{}),(.24,K(hips=(.03,-.06,-.10),turn=(-2,-5,4),spine=(-3,-11,5),head=(-6,-22,12),jaw=(36,),lash=(14,10))),(.55,K(hips=(.01,-.04,-.03),spine=(0,-3,1),head=(2,-6,3))),(1,{})],None,False)
C['hit2']=(.55,[(0,{}),(.28,K(hips=(-.03,-.12,-.06),turn=(4,5,-5),spine=(7,9,-5),head=(24,16,-8),jaw=(12,),lash=(-10,-10))),(.55,K(hips=(-.01,-.05,-.02),spine=(3,3,-1),head=(12,5,-3))),(1,{})],None,False)
C['salute']=(2.4,[(0,{}),(.30,K(hips=(0,.02,-.16),turn=(20,0,0),spine=(9,0,0),head=(-6,0,0),jaw=(30,),FR=(.0,.42,0,0),FL=(.0,.36,0,0),lash=(44,0))),(.60,K(hips=(0,.03,-.18),turn=(21,0,0),spine=(9,0,0),head=(-16,6,4),jaw=(46,),FR=(.0,.42,0,0),FL=(.0,.36,0,0),lash=(48,0))),(.84,K(FR=(0,.16,.05,12),FL=(0,.06,0,0),lash=(18,0))),(1,{})],LASH(2,10),False)      # a long stretch, and a yawn
SAT=dict(turn=(-28,0,0),HR=(.03,.18,0,0),HL=(.03,.24,0,0),FR=(0,.02,0,0),FL=(0,-.02,0,0))
C['display']=(3.0,[(0,{}),(.16,K(hips=(0,-.14,-.08),head=(8,0,0),jaw=(16,))),(.32,K(hips=(0,-.40,-.12),spine=(-6,0,0),head=(6,0,0),lash=(10,24),**SAT)),(.48,K(hips=(0,-.40,-.12),spine=(-6,0,0),head=(-14,-8,0),jaw=(46,),lash=(10,30),**SAT)),(.66,K(hips=(0,-.40,-.12),spine=(-6,0,0),head=(-16,10,0),jaw=(48,),lash=(10,24),**SAT)),(.84,K(hips=(0,-.10,-.04),head=(4,0,0))),(1,{})],breathe(3,(2,8)),False)      # he sits as he was carved to sit
def roar(u,v):a=ease(u,.24,.34)*(1-ease(u,.72,.84));v['head']=v['head']+[1.3*a*S_(u*88),1.0*a*S_(u*71),0];v['jaw']=v['jaw']+1.6*a*S_(u*97);LASH(4,14)(u,v)
C['taunt']=(2.0,[(0,{}),(.18,K(hips=(0,-.12,-.10),spine=(2,0,0),head=(2,0,0),jaw=(8,),lash=(-6,0))),(.34,K(hips=(0,-.13,.08),turn=(3,0,0),spine=(4,0,0),head=(0,-9,8),jaw=(48,),FR=(.02,.20,0,0))),(.68,K(hips=(0,-.13,.09),turn=(3,0,0),spine=(4,0,0),head=(-2,12,-8),jaw=(47,),FR=(.02,.20,0,0))),(.84,K(head=(6,2,0),FR=(.01,.10,.03,8))),(1,{})],roar,False)
C['watch']=(3.6,[(0,{}),(.20,K(hips=(-.01,-.05,0),spine=(0,-12,0),head=(4,-44,2),jaw=(12,))),(.42,K(hips=(-.01,-.05,0),spine=(0,-12,0),head=(2,-48,2),jaw=(14,))),(.62,K(hips=(.01,-.05,0),spine=(0,12,0),head=(4,44,-2),jaw=(12,))),(.82,K(hips=(.01,-.05,0),spine=(0,12,0),head=(2,48,-2),jaw=(16,))),(1,{})],breathe(2,(2,18)),False)
SIDE=dict(turn=(0,-8,-85),spine=(2,-4,-2),grip=(0,),FR=(-.04,.14,.02,14),FL=(-.10,.26,.0,18),HR=(-.04,.16,.02,10),HL=(-.10,.04,.0,14))
C['death']=(2.0,[(0,{}),(.12,K(hips=(0,-.05,-.11),turn=(-7,4,3),spine=(-9,8,5),head=(-24,12,8),jaw=(48,),FR=(.02,.10,.16,20),lash=(20,0))),(.30,K(hips=(0,-.20,.02),turn=(15,2,2),spine=(10,2,4),head=(20,4,6),jaw=(20,),FR=(.04,-.20,.02,56),FL=(.04,-.10,.02,50),lash=(-10,0),run=(.95,))),(.43,K(hips=(-.02,-.20,-.02),turn=(8,0,-6),spine=(3,-2,-2),head=(-6,-6,-4),jaw=(34,),FR=(.04,-.0,.0,16),FL=(.04,-.10,.02,48),run=(.4,))),(.57,K(hips=(-.10,-.52,.0),turn=(6,-6,-38),spine=(6,-4,-12),head=(14,-10,-28),jaw=(24,),FR=(.0,-.02,.02,30),FL=(.08,.08,.04,16),HR=(0,0,.02,16),HL=(.04,.06,.03,10),grip=(.5,),run=(0,))),
  (.71,K(hips=(-.24,-.77,.0),head=(6,-14,-86),jaw=(18,),lash=(0,0),run=(0,),**SIDE)),(.78,K(hips=(-.24,-.75,.0),head=(2,-16,-80),jaw=(18,),run=(0,),**SIDE)),(1,K(hips=(-.24,-.775,.0),head=(8,-14,-88),jaw=(14,),lash=(0,0),run=(0,),**SIDE))],None,False)
for n,(T,k,e,l) in C.items():      # every pose here says where all four paws are: a paw it leaves out is standing
    for u,v in k:
        for q in ('FR','FL','HR','HL'):v.setdefault(q,Mv.stand[q])
        v.setdefault('grip',(1,))
if __name__=='__main__':run(tag,Mv,C,sys.argv[2].split(',') if len(sys.argv)>2 else None,FALL+['splash']*bool(FALL))
