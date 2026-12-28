# How the Dog of Tyre moves: quick, low and glad of it. python tyredog_moves.py STAR [clip,clip]
#   wag (up, side)  the root of his tail in degrees; the rest of it follows on springs, as his ears, shells and cloak do
import sys,os,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from prowl import *
from hound import TALL
STAR=int(sys.argv[1]);tag=f'd{STAR}';P=figure(tag);J=P.J;S_=np.sin;tau=2*np.pi;ease=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
class Hound(Prowler):
    BASE=dict(Prowler.BASE,wag=(0,0))
    def solve(s,v):
        G,X=super().solve(v);a,b=v['wag'];G['tail_1']=G['hips']@Rt.from_rotvec([0,np.radians(b),0]).as_matrix()@rx(a);X['tail_1']=X['hips']+G['hips']@(J['tail_1']-J['hips']);return G,X
CH=[dict(bones=[f'tail_{i}' for i in range(2,6)],tip=tuple(TALL((0,.545,-1.44))),k=[420,300,220,160],c=9,g=.6,lim=[36,44,52,60],hit=[('hind_L_2','hind_L_3',.07),('hind_R_2','hind_R_3',.07)],r=.03)]
for S,m in (('L',1),('R',-1)):CH.append(dict(bones=[f'ear_{S}_1',f'ear_{S}_2'],tip=tuple(TALL((m*.205,1.36,.69))),k=[230,130],c=9,g=2.5,lim=[42,48]))
for b in P.B:
    if b.startswith('charm'):CH.append(dict(bones=[b],tip=tuple(J[b]+[0,-.09,.01]),k=60,c=4,g=6,lim=34))
if STAR==3:
    for S,m in (('L',1),('R',-1)):
        for k,z in (('a',.30),('b',.08)):CH.append(dict(bones=[f'cape_{S}{k}_{i}' for i in (1,2,3)],tip=tuple(TALL((m*.29,.40,z))),k=[120,80,55],c=7,g=5,lim=[26,32,40],hit=[(f'fore_{S}_1',f'fore_{S}_2',.12),(f'fore_{S}_2',f'fore_{S}_3',.10)],r=.03))
Mv=Hound(P,CH,dict(head=(2,0,0),wag=(8,0),FR=(0,.02,0,0),FL=(0,-.04,0,0),HR=(0,-.04,0,0),HL=(0,.05,0,0)))
WAG=lambda n,a:lambda u,v:v.__setitem__('wag',v['wag']+[0,a*S_(tau*u*n)])
def pant(n=2,wag=(8,16)):
    def f(u,v):w=S_(tau*u*n);v['hips']=v['hips']+[0,-.004*(1+w),0];v['spine']=v['spine']+[1.0*w,0,0];v['jaw']=v['jaw']+2.5*(1+S_(tau*u*n*3));v['turn']=v['turn']+[0,1.2*S_(tau*u*wag[0]-.6),0];WAG(*wag)(u,v)
    return f
def walk(u,v):      # a trot: legs in opposite pairs, a moment with no foot down
    duty=.50;st=.52
    for L,ph in (('HL',0),('FR',.03),('HR',.5),('FL',.53)):
        x=(u-ph)%1;y=np.zeros(4)
        if x<duty:q=x/duty;y[1]=st*(.5-q);y[3]=14*ease(q,.7,1)
        else:q=(x-duty)/(1-duty);e=q*q*(3-2*q);y[1]=st*(e-.5);y[2]=(.15 if L[0]=='F' else .12)*np.sin(np.pi*q)**1.1;y[3]=(46 if L[0]=='F' else 30)*np.sin(np.pi*min(1,q*1.1))*(1-q)
        y[0]=-.03;v[L]=y
    v['hips']=np.array([0,-.035+.030*np.cos(2*tau*(u-.02)),0]);v['turn']=np.array([1.5*S_(2*tau*u),4*S_(tau*(u-.05)),2*S_(tau*u)]);v['spine']=np.array([-2.0*S_(2*tau*u+.4),-7*S_(tau*(u-.05)),-3*S_(tau*u)]);v['head']=np.array([6+3*S_(2*tau*u+1.),0,0]);v['jaw']=np.array([6.+2*S_(2*tau*u)]);v['wag']=np.array([20+5*S_(2*tau*u),14*S_(tau*u)])
K=dict;C={}
C['idle']=(4.8,[(0,{}),(.16,K(head=(4,-14,-3))),(.30,K(head=(22,-20,0),spine=(4,0,0))),(.40,K(head=(24,-12,0),spine=(4,0,0))),(.54,K(head=(-6,16,4),wag=(16,0))),(.72,K(head=(-4,14,12),wag=(16,0))),(.86,K(head=(2,4,2))),(1,{})],pant(4,(9,17)),True)
C['walk']=(.62,[(0,{}),(1,{})],walk,True)
BITE=lambda a:(.92,[(0,{}),(.22,K(hips=(0,-.11,-.16),turn=(4,-2*a,0),spine=(4,-6*a,0),head=(6,-10*a,-4*a),jaw=(6,),wag=(-6,0),HR=(0,-.05,0,0))),(.38,K(hips=(0,-.02,.16),turn=(-6,4*a,0),spine=(-3,10*a,-4*a),head=(-10,12*a,-14*a),jaw=(30,),wag=(26,0),FL=(0,.20,.10,14),FR=(0,.24,.12,14))),(.46,K(hips=(0,-.05,.26),turn=(2,4*a,0),spine=(6,10*a,-4*a),head=(10,12*a,-16*a),jaw=(-3,),wag=(30,0),FL=(0,.26,0,0),FR=(0,.30,0,0))),
  (.55,K(hips=(0,-.06,.20),spine=(5,-6*a,3*a),head=(12,-14*a,10*a),jaw=(-3,),FL=(0,.26,0,0),FR=(0,.30,0,0))),(.63,K(hips=(0,-.06,.13),spine=(4,4*a,0),head=(10,12*a,-6*a),jaw=(-2,),FL=(0,.22,0,0),FR=(0,.24,0,0))),(.82,K(hips=(0,-.02,.02),FL=(0,.06,.06,14),FR=(0,.10,0,0))),(1,{})],WAG(4,10),False)
C['attack']=BITE(1);C['attack2']=BITE(-1)
C['attack3']=(1.0,[(0,{}),(.20,K(hips=(0,-.10,-.12),turn=(3,0,0),spine=(4,8,0),head=(8,6,0))),(.36,K(hips=(0,.02,-.04),turn=(-24,0,0),spine=(-10,-6,0),head=(-8,-6,0),jaw=(14,),FR=(.04,.24,.62,40),FL=(.02,.10,.44,46),wag=(10,0))),(.47,K(hips=(0,-.06,.14),turn=(4,0,0),spine=(9,4,0),head=(14,4,0),jaw=(8,),FR=(-.03,.42,.04,0),FL=(.0,.22,0,0),wag=(30,0))),(.58,K(hips=(0,-.07,.12),turn=(4,0,0),spine=(9,4,0),head=(12,4,0),FR=(-.03,.30,.0,0),FL=(0,.22,0,0))),(.80,K(FR=(0,.12,.06,14),FL=(0,.04,0,0))),(1,{})],WAG(4,10),False)      # both forepaws, digging
C['attack4']=(1.2,[(0,{}),(.20,K(hips=(0,-.20,-.16),turn=(3,0,0),spine=(3,0,0),head=(0,0,0),wag=(-10,0))),(.36,K(hips=(0,.24,.10),turn=(-18,0,0),spine=(-6,0,0),head=(-12,0,0),jaw=(26,),FR=(0,.26,.44,50),FL=(0,.20,.38,54),HR=(0,-.16,.10,40),HL=(0,-.10,.08,40),grip=(.3,),wag=(26,0))),(.46,K(hips=(0,.20,.26),turn=(8,0,0),spine=(6,0,0),head=(6,0,0),jaw=(32,),FR=(0,.34,.16,10),FL=(0,.30,.14,10),HR=(0,-.06,.22,20),HL=(0,0,.22,20),grip=(.2,),wag=(36,0))),(.55,K(hips=(0,-.12,.22),turn=(7,0,0),spine=(9,0,0),head=(20,0,-8),jaw=(-3,),FR=(.02,.28,0,0),FL=(.02,.24,0,0),HR=(0,.10,0,0),HL=(0,.12,0,0))),(.64,K(hips=(0,-.10,.18),turn=(6,0,0),spine=(8,-6,0),head=(16,-16,10),jaw=(-3,),FR=(.02,.28,0,0),FL=(.02,.24,0,0),HR=(0,.10,0,0),HL=(0,.12,0,0))),(.72,K(hips=(0,-.08,.14),head=(12,14,-8),jaw=(-2,),FR=(.02,.28,0,0),FL=(.02,.24,0,0),HR=(0,.10,0,0),HL=(0,.12,0,0))),(.88,K(FR=(0,.10,.05,12),FL=(0,.04,0,0),HL=(0,.06,.04,10))),(1,{})],WAG(5,8),False)
# Purple Bite: he drops to the floor, is gone, and is behind them with his teeth shut
C['cast']=(1.3,[(0,{}),(.20,K(hips=(0,-.30,-.14),turn=(6,0,0),spine=(4,0,0),head=(-4,0,0),jaw=(4,),wag=(-14,0),FR=(.03,.10,0,0),FL=(.03,.04,0,0))),(.28,K(hips=(0,-.31,-.16),turn=(6,0,0),spine=(4,0,0),head=(-6,0,0),jaw=(8,),wag=(-14,0),FR=(.03,.10,0,0),FL=(.03,.04,0,0))),(.40,K(hips=(0,.26,.16),turn=(-14,0,0),spine=(-6,0,0),head=(-14,10,-10),jaw=(34,),FR=(0,.34,.40,40),FL=(0,.28,.34,44),HR=(0,-.22,.12,44),HL=(0,-.18,.10,44),grip=(.2,),wag=(34,0))),(.50,K(hips=(0,-.08,.26),turn=(4,0,0),spine=(8,6,-4),head=(14,10,-18),jaw=(-4,),FR=(.03,.30,0,0),FL=(.03,.24,0,0),HR=(0,.10,0,0),HL=(0,.14,0,0),wag=(30,0))),
  *[(.56+.05*i,K(hips=(0,-.08,.20),turn=(4,0,0),spine=(6,8*a,-4*a),head=(12,20*a,-14*a),jaw=(-4,),FR=(.03,.30,0,0),FL=(.03,.24,0,0),HR=(0,.10,0,0),HL=(0,.14,0,0))) for i,a in enumerate((-1,1,-.8,.6))],(.82,K(head=(-14,0,0),jaw=(12,),FR=(.02,.14,.05,12),FL=(.02,.10,0,0),HL=(0,.08,0,0),wag=(30,0))),(1,{})],WAG(6,9),False)
C['hit']=(.48,[(0,{}),(.24,K(hips=(.03,-.06,-.09),turn=(-2,-5,5),spine=(-2,-10,5),head=(-4,-22,12),jaw=(14,),wag=(-10,0))),(.55,K(hips=(.01,-.04,-.03),spine=(0,-3,1),head=(2,-6,3),jaw=(5,))),(1,{})],None,False)
C['hit2']=(.52,[(0,{}),(.28,K(hips=(-.03,-.12,-.06),turn=(4,5,-5),spine=(6,9,-5),head=(24,16,-8),jaw=(4,),wag=(-14,0))),(.55,K(hips=(-.01,-.05,-.02),spine=(3,3,-1),head=(12,5,-3))),(1,{})],None,False)
C['salute']=(2.2,[(0,{}),(.30,K(hips=(0,.0,-.12),turn=(18,0,0),spine=(12,0,0),head=(10,0,0),jaw=(10,),FR=(.02,.34,0,0),FL=(.02,.30,0,0),wag=(40,0))),(.62,K(hips=(0,.0,-.12),turn=(18,0,0),spine=(12,0,0),head=(4,8,10),jaw=(14,),FR=(.02,.34,0,0),FL=(.02,.30,0,0),wag=(40,0))),(.84,K(FR=(0,.12,.05,12),FL=(0,.06,0,0),wag=(24,0))),(1,{})],WAG(9,24),False)      # the way a dog asks to play
C['display']=(2.6,[(0,{}),(.16,K(hips=(0,-.12,-.08),head=(16,0,0))),(.32,K(hips=(0,-.40,-.10),turn=(-26,0,0),spine=(-8,0,0),head=(-44,0,0),jaw=(20,),HR=(.03,.16,0,0),HL=(.03,.22,0,0),FR=(0,.0,0,0),FL=(0,-.02,0,0),wag=(20,0))),(.66,K(hips=(0,-.40,-.10),turn=(-26,0,0),spine=(-8,0,0),head=(-48,6,0),jaw=(22,),HR=(.03,.16,0,0),HL=(.03,.22,0,0),FR=(0,.0,0,0),FL=(0,-.02,0,0),wag=(20,0))),(.84,K(hips=(0,-.08,-.03),head=(-4,0,0),jaw=(6,))),(1,{})],lambda u,v:(v.__setitem__('jaw',v['jaw']+1.5*S_(u*70)*ease(u,.3,.4)*(1-ease(u,.6,.7))),WAG(5,12)(u,v)),False)      # he sits and howls
def bark(u,v):
    for t in (.26,.42,.60):a=np.exp(-((u-t)/.030)**2);v['jaw']=v['jaw']+26*a;v['head']=v['head']+[-10*a,0,0];v['hips']=v['hips']+[0,.03*a,.05*a];v['spine']=v['spine']+[-3*a,0,0]
    WAG(8,9)(u,v)
C['taunt']=(1.8,[(0,{}),(.16,K(hips=(0,-.09,-.04),turn=(4,0,0),head=(8,0,0),FR=(.04,.12,0,0),FL=(.04,.08,0,0),wag=(34,0))),(.74,K(hips=(0,-.09,-.02),turn=(4,0,0),head=(8,0,0),FR=(.04,.12,0,0),FL=(.04,.08,0,0),wag=(34,0))),(1,{})],bark,False)
C['watch']=(3.2,[(0,{}),(.20,K(spine=(0,-12,0),head=(0,-48,3))),(.40,K(spine=(0,-12,0),head=(-4,-50,14))),(.62,K(spine=(0,12,0),head=(0,48,-3))),(.80,K(spine=(0,12,0),head=(4,48,-10))),(1,{})],pant(2,(7,14)),False)
SIDE=dict(turn=(0,-8,-86),spine=(2,-4,-2),grip=(0,),FR=(-.04,.14,.02,14),FL=(-.10,.26,.0,18),HR=(-.04,.16,.02,10),HL=(-.10,.04,.0,14))
C['death']=(1.8,[(0,{}),(.12,K(hips=(0,-.05,-.10),turn=(-6,4,3),spine=(-8,8,5),head=(-24,12,8),jaw=(26,),FR=(.02,.10,.14,20),wag=(-10,0))),(.30,K(hips=(0,-.20,.02),turn=(15,2,2),spine=(10,2,4),head=(22,4,6),jaw=(8,),FR=(.04,-.18,.02,54),FL=(.04,-.10,.02,50),wag=(-14,0))),(.42,K(hips=(-.02,-.22,-.02),turn=(9,0,-6),spine=(4,-2,-2),head=(-6,-6,-4),jaw=(16,),FR=(.04,-.02,.0,20),FL=(.04,-.10,.02,48),wag=(-10,0),grip=(1,))),(.56,K(hips=(-.10,-.60,.0),turn=(6,-6,-40),spine=(6,-4,-12),head=(14,-10,-30),jaw=(12,),FR=(.0,-.02,.02,30),FL=(.08,.08,.04,16),HR=(0,0,.02,16),HL=(.04,.06,.03,10),grip=(.5,))),
  (.70,K(hips=(-.24,-.925,.0),head=(6,-14,-88),jaw=(9,),wag=(0,0),**SIDE)),(.77,K(hips=(-.24,-.905,.0),head=(2,-16,-82),jaw=(9,),**SIDE)),(1,K(hips=(-.24,-.93,.0),head=(8,-14,-90),jaw=(6,),wag=(0,0),**SIDE))],None,False)
# every pose here says where all four paws are: a paw it leaves out is standing
for n,(T,k,e,l) in C.items():
    for u,v in k:
        for q in ('FR','FL','HR','HL'):v.setdefault(q,Mv.stand[q])
        v.setdefault('grip',(1,))
if __name__=='__main__':run(tag,Mv,C,sys.argv[2].split(',') if len(sys.argv)>2 else None)
