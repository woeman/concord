# How the Rat of the Dam moves: python rat_moves.py STAR [clip,clip]. Quick, low and always sniffing; under the wall it goes slower, and hits harder. Its tail keeps to the ground whatever the rest of it does.
import sys,os,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from prowl import *
STAR=int(sys.argv[1]);tag=f'm{STAR}';I=json.load(open(tag+'.json'));Bn=json.load(open(tag+'-bones.json'));S_=np.sin;tau=2*np.pi;ease=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
class P_:pass
P=P_();P.B=Bn['order'];P.UP=Bn['up'];P.J=J={k:np.array(v) for k,v in I['joints'].items()}
class Rat(Prowler):
    BASE=dict(Prowler.BASE,wag=(0,0))
    def solve(s,v):
        v={**v,'jaw':np.minimum(v['jaw'],19)}      # a long jaw: any wider and it sinks into the throat
        G,X=super().solve(v);mz=np.array(Bn['muzzle'])
        for _ in range(12):      # its nose may touch the ground, never go through it
            if abs(v['head'][2])>45 or (X['head']+G['head']@(mz-J['head']))[1]>.045:break
            v={**v,'head':v['head']-[3.5,0,0]};G,X=super().solve(v)
        up,sd=v['wag'];k=float(v['grip'][0]);root=X['hips']+G['hips']@(J['tail_1']-J['hips']);X['tail_1']=root;drop=np.degrees(np.arctan2(root[1]-J['tail_1'][1],.55));R=Rt.from_euler('YX',[sd,-np.clip(drop,-40,55)+up],degrees=True).as_matrix();G['tail_1']=R;return G,X
CH=[dict(bones=[f'tail_{i}' for i in range(2,6)],tip=tuple(Bn['tip']),k=[620,440,320,240],c=12,g=0,lim=[26,34,42,50])]
if STAR==3:CH.append(dict(bones=['wall'],tip=tuple(J['wall']+[0,.7,0]),k=[1500],c=20,g=0,lim=[3]))
gape={1:0,2:6,3:1}[STAR];Mv=Rat(P,CH,dict(head=(0,0,0),jaw=(gape,),FR=(0,.02,0,0),FL=(0,-.05,0,0),HR=(0,-.03,0,0),HL=(0,.05,0,0)))
def sniff(n,a=1.,sway=1):      # quick small breaths at the nose, slow ones in the flanks
    def f(u,v):b=S_(tau*u*2);v['hips']=v['hips']+[0,-.007*(1+b),0];v['spine']=v['spine']+[1.1*b,0,0];v['head']=v['head']+[a*1.5*S_(tau*u*n),a*.5*S_(tau*u*n*.5),0];v['jaw']=v['jaw']+.8*(1+S_(tau*u*n));v['wag']=v['wag']+[0,7*S_(tau*u*sway)]
    return f
def scurry(u,v):
    d={1:.52,2:.55,3:.62}[STAR];st={1:.40,2:.40,3:.40}[STAR]
    for L,ph in (('HL',0),('FR',.06),('HR',.5),('FL',.56)):
        x=(u-ph)%1;y=np.zeros(4)
        if x<d:q=x/d;y[1]=st*(.5-q);y[3]=20*ease(q,.65,1)*(L[0]=='H')
        else:q=(x-d)/(1-d);e=q*q*(3-2*q);y[1]=st*(e-.5);y[2]=(.10 if L[0]=='F' else .075)*np.sin(np.pi*q)**1.1;y[3]=(34 if L[0]=='F' else 26)*np.sin(np.pi*min(1,q*1.1))*(1-q)
        y[0]=-.02;v[L]=y
    k=1. if STAR<3 else .6;v['hips']=np.array([.012*S_(tau*u),-.018+.016*k*np.cos(2*tau*u),0]);v['turn']=np.array([1.5*S_(2*tau*u),7*k*S_(tau*(u-.05)),3*k*S_(tau*u)]);v['spine']=np.array([-1.8*S_(2*tau*u+.4),-12*k*S_(tau*(u-.05)),-3*k*S_(tau*u)]);v['head']=np.array([3+2.5*S_(2*tau*u+1.),0,0]);v['wag']=np.array([0,16*S_(tau*u+1.)]);v['jaw']=np.array([gape+1.5])
K=dict;C={}
C['idle']=(4.6,[(0,{}),(.14,K(head=(-7,-14,-4))),(.26,K(head=(6,-18,0))),(.40,K(head=(10,-4,0))),(.54,K(head=(-9,13,5))),(.70,K(head=(-6,16,10))),(.86,K(head=(4,4,2))),(1,{})],sniff(9),True)
C['walk']=({1:.50,2:.58,3:.86}[STAR],[(0,{}),(1,{})],scurry,True)
# a bite, and it hangs on and tears
bite=lambda a:(.95,[(0,{}),(.22,K(hips=(0,-.07,-.13),turn=(3,-3*a,0),spine=(3,-9*a,0),head=(2,-12*a,-5*a),jaw=(6,))),(.36,K(hips=(0,.0,.06),turn=(-5,3*a,0),spine=(-3,7*a,-3*a),head=(-16,9*a,-12*a),jaw=(36,),FL=(0,.12,.08,14),FR=(0,.16,.10,14))),(.46,K(hips=(0,-.04,.20),turn=(3,4*a,0),spine=(5,10*a,-3*a),head=(12,11*a,-16*a),jaw=(-1,),FL=(0,.22,0,0),FR=(0,.26,0,0))),
  (.56,K(hips=(0,-.05,.15),spine=(4,-7*a,3*a),head=(8,-16*a,13*a),jaw=(0,),FL=(0,.22,0,0),FR=(0,.26,0,0))),(.65,K(hips=(0,-.05,.10),spine=(3,6*a,-2*a),head=(6,14*a,-10*a),jaw=(0,),FL=(0,.18,0,0),FR=(0,.20,0,0))),(.82,K(hips=(0,-.02,.02),FL=(0,.05,.05,14),FR=(0,.08,0,0))),(1,{})],lambda u,v:v.__setitem__('wag',v['wag']+[0,16*S_(tau*u*2)]),False)
C['attack']=bite(1);C['attack2']=bite(-1)
hi={1:-34,2:-31,3:-22}[STAR];q_=-hi/34
sit=dict(hips=(0,-.06,-.07),turn=(hi,0,0),spine=(-9*q_,0,0),head=(6,0,0),jaw=(gape+4,),FR=(-.03,.10,.44*q_,46),FL=(-.03,.10,.42*q_,46),HR=(.03,.02,0,0),HL=(.03,.02,0,0))
# both hands raked down, claws first
C['attack3']=(1.0,[(0,{}),(.18,K(hips=(0,-.08,-.08),turn=(3,0,0),head=(6,0,0))),(.34,sit),(.40,{**sit,'head':(-4,0,0),'jaw':(28,)}),(.50,K(hips=(0,-.09,.13),turn=(5,0,0),spine=(7,0,0),head=(8,0,0),jaw=(14,),FR=(-.03,.24,0,0),FL=(-.03,.20,0,0))),(.62,K(hips=(0,-.08,.08),turn=(4,0,0),spine=(5,0,0),head=(5,0,0),FR=(-.03,.16,0,0),FL=(-.03,.12,0,0))),(.82,K(FR=(0,.06,.05,14),FL=(0,.02,0,0))),(1,{})],None,False)
# gnawing: head sideways, five quick cuts
def gnaw(a0,a1,n):
    def f(u,v):a=ease(u,a0,a0+.05)*(1-ease(u,a1-.05,a1));w=S_((u-a0)/(a1-a0)*tau*n);v['jaw']=v['jaw']+a*(9+11*w);v['head']=v['head']+[a*4.5*w,a*3*S_((u-a0)/(a1-a0)*tau*n*.5),0]
    return f
C['attack4']=(1.25,[(0,{}),(.16,K(hips=(0,-.07,-.12),spine=(3,6,0),head=(-4,8,0))),(.30,K(hips=(0,-.03,.08),turn=(-3,-3,0),spine=(-2,-6,0),head=(-12,-8,22),jaw=(28,),FR=(0,.14,.10,14))),(.40,K(hips=(0,-.05,.19),turn=(3,-3,0),spine=(5,-7,0),head=(8,-6,30),jaw=(0,),FR=(0,.24,0,0),FL=(0,.18,0,0))),(.70,K(hips=(0,-.05,.18),turn=(3,3,0),spine=(5,5,0),head=(8,6,26),jaw=(0,),FR=(0,.24,0,0),FL=(0,.18,0,0))),(.85,K(hips=(0,-.02,.03),head=(-8,0,0),jaw=(gape+6,),FR=(0,.08,.04,12))),(1,{})],gnaw(.40,.70,4),False)
# Through the Wall: up on its haunches, all its teeth out; then it is through. The bite lands at one second
C['cast']=(1.7,[(0,{}),(.10,K(hips=(0,-.09,-.06),turn=(3,0,0),head=(10,0,0),jaw=(3,))),(.24,sit),(.36,{**sit,'head':(-12,10,8),'jaw':(26,)}),(.46,{**sit,'turn':(hi*1.06,0,0),'head':(-20,0,0),'jaw':(38,)}),(.53,K(hips=(0,.06,.18),turn=(-8,0,0),spine=(-2,0,0),head=(-10,0,-10),jaw=(42,),FR=(0,.26,.24,20),FL=(0,.22,.20,24),HR=(0,-.06,.05,30),HL=(0,-.04,.05,30))),(.588,K(hips=(0,-.08,.30),turn=(5,0,0),spine=(7,0,0),head=(14,0,-18),jaw=(-2,),FR=(.03,.34,0,0),FL=(.03,.30,0,0),HR=(0,.10,0,14),HL=(0,.12,0,14))),
  (.80,K(hips=(0,-.07,.22),turn=(4,0,0),spine=(6,0,0),head=(10,0,18),jaw=(0,),FR=(.03,.30,0,0),FL=(.03,.26,0,0),HR=(0,.08,0,6),HL=(0,.10,0,6))),(.90,K(hips=(0,-.02,.05),head=(-12,0,0),jaw=(gape+8,),FR=(0,.10,.05,12),FL=(0,.06,0,0))),(1,{})],gnaw(.60,.82,4),False)
C['hit']=(.45,[(0,{}),(.22,K(hips=(.02,-.05,-.09),turn=(-3,-5,5),spine=(-3,-11,5),head=(-10,-20,10),jaw=(gape+14,))),(.55,K(hips=(.01,-.03,-.03),spine=(-1,-3,1),head=(3,-6,3))),(1,{})],None,False)
C['hit2']=(.5,[(0,{}),(.26,K(hips=(-.02,-.09,-.05),turn=(4,6,-5),spine=(6,9,-5),head=(12,14,-8),jaw=(gape+4,))),(.55,K(hips=(-.01,-.05,-.02),spine=(3,3,-1),head=(8,5,-3))),(1,{})],None,False)
# it sits up and washes its face
def wash(u,v):a=ease(u,.24,.32)*(1-ease(u,.70,.78));w=S_(tau*u*7);v['FR']=v['FR']+a*np.array([-.03,.02,.06*w,0]);v['FL']=v['FL']+a*np.array([-.03,.02,-.06*w,0]);v['head']=v['head']+[a*(8+4*w),0,a*5*w]
C['salute']=(2.3,[(0,{}),(.14,K(hips=(0,-.08,-.05),head=(8,0,0))),(.26,{**sit,'FR':(-.09,.14,.56*q_,60),'FL':(-.09,.14,.56*q_,60)}),(.74,{**sit,'FR':(-.09,.14,.56*q_,60),'FL':(-.09,.14,.56*q_,60)}),(.88,K(hips=(0,-.06,.02),head=(4,0,0))),(1,{})],wash,False)
C['display']=(2.8,[(0,{}),(.12,K(hips=(0,-.08,-.05),head=(10,0,0))),(.28,{**sit,'head':(-14,16,4),'jaw':(gape+18,)}),(.46,{**sit,'head':(-16,-16,-4),'jaw':(gape+22,)}),(.62,{**sit,'head':(-22,0,0),'jaw':(38,)}),(.74,K(hips=(0,-.09,.08),turn=(4,0,0),spine=(5,0,0),head=(8,0,0),FR=(0,.10,0,0),FL=(0,.06,0,0))),(.88,K(head=(-6,0,0),jaw=(gape+6,))),(1,{})],lambda u,v:v.__setitem__('wag',v['wag']+[0,14*S_(tau*u*3)]),False)
C['taunt']=(2.0,[(0,{}),(.16,K(hips=(0,-.08,-.10),turn=(3,0,0),head=(-4,-10,-10),jaw=(gape+8,))),(.80,K(hips=(0,-.06,-.04),head=(-6,10,10),jaw=(gape+8,))),(1,{})],gnaw(.18,.80,9),False)
C['watch']=(3.2,[(0,{}),(.20,K(spine=(0,-14,0),head=(-8,-32,0))),(.40,K(spine=(0,-14,0),head=(2,-34,0))),(.62,K(spine=(0,14,0),head=(-8,32,0))),(.80,K(spine=(0,14,0),head=(2,34,0))),(1,{})],sniff(8),False)
# it spins once, drops, and rolls on its side; under the wall, its legs give and it goes down flat
if STAR<3:C['death']=(1.8,[(0,{}),(.12,K(hips=(0,-.04,-.08),turn=(-8,8,4),spine=(-5,14,4),head=(-22,20,10),jaw=(30,),FR=(0,.06,.10,20))),(.28,K(hips=(-.04,-.12,.02),turn=(6,-10,-10),spine=(4,-16,-6),head=(12,-20,-14),jaw=(14,),FR=(0,-.06,.04,20),FL=(0,.06,.02,20))),(.44,K(hips=(-.14,-.16,.0),turn=(0,-12,-52),spine=(2,-8,-8),head=(6,-10,-46),jaw=(18,),FR=(0,-.02,.10,20),FL=(-.04,.10,.16,30),HR=(0,0,.08,10),HL=(-.04,.06,.14,16),grip=(.4,))),(.58,K(hips=(-.20,-.255,.0),turn=(0,-12,-88),spine=(2,-6,-3),head=(4,-10,-86),jaw=(12,),FR=(-.04,.02,.03,16),FL=(-.10,.14,.0,30),HR=(-.04,.0,.03,8),HL=(-.10,.10,.0,16),grip=(0,))),
  (.64,K(hips=(-.20,-.235,.0),turn=(0,-12,-85),head=(0,-12,-82),jaw=(14,),FR=(-.04,.02,.03,16),FL=(-.10,.12,.0,30),HL=(-.10,.10,.0,16),grip=(0,))),(1,K(hips=(-.20,-.265,.0),turn=(0,-12,-90),spine=(3,-6,-3),head=(8,-10,-88),jaw=(10,),FR=(-.05,.0,.03,26),FL=(-.13,.06,.0,40),HR=(-.05,.0,.03,14),HL=(-.13,.12,.0,22),grip=(0,)))],None,False)
else:
    flat=dict(FR=(.16,.10,0,0),FL=(.16,.02,0,0),HR=(.12,.06,0,0),HL=(.12,.10,0,0));C['death']=(2.0,[(0,{}),(.12,K(hips=(0,-.04,-.06),turn=(-6,4,3),spine=(-4,8,3),head=(-20,12,6),jaw=(26,),FR=(0,.06,.10,20))),(.30,K(hips=(.02,-.14,.02),turn=(5,-3,-5),spine=(5,-4,-3),head=(14,-8,-6),jaw=(10,),FR=(.05,-.06,0,14),FL=(.05,.04,0,10))),(.46,K(hips=(-.01,-.09,.0),turn=(-4,2,4),spine=(-3,2,2),head=(-14,6,4),jaw=(20,),FR=(.08,.04,0,0),FL=(.08,.0,0,0))),(.66,K(hips=(0,-.265,.02),turn=(1,0,-2),spine=(3,0,-1),head=(18,-6,-8),jaw=(8,),**flat)),(.72,K(hips=(0,-.245,.02),turn=(1,0,-2),spine=(2,0,-1),head=(14,-6,-8),jaw=(10,),**flat)),(1,K(hips=(0,-.275,.02),turn=(1,0,-2),spine=(4,0,-1),head=(20,-8,-12),jaw=(5,),**flat))],None,False)
def _one(n):T,k,e,l=C[n];return n,Mv.clip(T,k,e,l)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    with ProcessPoolExecutor(4,mp_context=mp.get_context('fork')) as ex:F=dict(ex.map(_one,sys.argv[2].split(',') if len(sys.argv)>2 else list(C)))
    write(tag,C,F,J,slide=[])
