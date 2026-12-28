# How the Behemoth moves: python behemoth_moves.py STAR [clip,clip]. Nothing about him hurries until he charges: he walks like a hill, opens a mouth as wide as a door, and brings his feet down.
import sys,os,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from prowl import *
STAR=int(sys.argv[1]);tag=f'b{STAR}';I=json.load(open(tag+'.json'));Bn=json.load(open(tag+'-bones.json'));S_=np.sin;tau=2*np.pi;ease=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
class P_:pass
P=P_();P.B=Bn['order'];P.UP=Bn['up'];P.J=J={k:np.array(v) for k,v in I['joints'].items()}
class Beast(Prowler):
    BASE=dict(Prowler.BASE,wag=(0,0))
    def solve(s,v):
        G,X=super().solve(v);mz=np.array(Bn['muzzle'])+[0,-.10,0]
        for _ in range(12):      # his chin may touch the ground, never go through it
            if abs(v['head'][2])>45 or (X['head']+G['head']@(mz-J['head']))[1]>.03+float(v['jaw'][0])*.004:break
            v={**v,'head':v['head']-[3.,0,0]};G,X=super().solve(v)
        up,sd=v['wag'];root=X['hips']+G['hips']@(J['tail_1']-J['hips']);X['tail_1']=root;low=min(0,root[1]-J['tail_1'][1]);R=Rt.from_euler('YX',[sd,np.clip(-low*95,0,50)+up],degrees=True).as_matrix();G['tail_1']=(G['hips']@R if v['grip'][0]>.3 and abs(v['turn'][2])<30 else G['hips']@Rt.from_euler('Y',sd,degrees=True).as_matrix());return G,X
CH=[dict(bones=[f'tail_{i}' for i in range(2,6)],tip=tuple(Bn['tip']),k=[420,300,220,170] if STAR==1 else [900,800,700,600],c=12 if STAR==1 else 26,g=0,lim=[26,34,42,50] if STAR==1 else [9,9,9,9])]
Mv=Beast(P,CH,dict(head=(0,0,0),FR=(0,.03,0,0),FL=(0,-.06,0,0),HR=(0,-.04,0,0),HL=(0,.06,0,0)))
def breathe(a=1.,ears=1):
    def f(u,v):b=S_(tau*u*2);v['hips']=v['hips']+[0,-.008*(1+b),0];v['spine']=v['spine']+[.7*b,0,0];v['head']=v['head']+[a*1.2*S_(tau*u*2+.8),0,0];v['jaw']=v['jaw']+.7*(1+S_(tau*u*2+.5));v['wag']=v['wag']+[0,(9 if STAR==1 else 4)*S_(tau*u)]
    return f
def tread(u,v):
    d=.66;st={1:.36,2:.37,3:.40}[STAR]
    for L,ph in (('HL',0),('FL',.22),('HR',.5),('FR',.72)):
        x=(u-ph)%1;y=np.zeros(4)
        if x<d:q=x/d;y[1]=st*(.5-q);y[3]=14*ease(q,.75,1)*(L[0]=='H')
        else:q=(x-d)/(1-d);e=q*q*(3-2*q);y[1]=st*(e-.5);y[2]=(.115 if L[0]=='F' else .085)*np.sin(np.pi*q)**1.2;y[3]=(26 if L[0]=='F' else 20)*np.sin(np.pi*min(1,q*1.1))*(1-q)
        v[L]=y
    v['hips']=np.array([.026*S_(tau*(u+.10)),-.030+.014*np.cos(2*tau*u+.5),0]);v['turn']=np.array([1.*S_(2*tau*u),3*S_(tau*(u-.05)),3.2*S_(tau*(u+.10))]);v['spine']=np.array([-1.2*S_(2*tau*u+.4),-6*S_(tau*(u-.05)),-3.6*S_(tau*(u+.12))]);v['head']=np.array([5+3*S_(2*tau*u+1.),2*S_(tau*u),0]);v['wag']=np.array([0,(12 if STAR==1 else 6)*S_(tau*u+1.)])
K=dict;C={}
C['idle']=(5.4,[(0,{}),(.16,K(head=(-3,-10,-3))),(.34,K(head=(5,-13,0))),(.50,K(head=(9,2,0),jaw=(5,))),(.66,K(head=(-4,12,4))),(.84,K(head=(3,8,2))),(1,{})],breathe(),True)
C['walk']=({1:.86,2:.96,3:1.14}[STAR],[(0,{}),(1,{})],tread,True)
# the great bite: the mouth opens as wide as a door, and shuts
bite=lambda a:(1.05,[(0,{}),(.24,K(hips=(0,-.05,-.12),turn=(2,-2*a,0),spine=(-3,-6*a,0),head=(-18,-9*a,-4*a),jaw=(44,))),(.36,K(hips=(0,.0,.02),turn=(-3,2*a,0),spine=(-4,3*a,-2*a),head=(-24,4*a,-8*a),jaw=(66,),FR=(0,.10,.07,10))),(.47,K(hips=(0,-.05,.17),turn=(2,3*a,0),spine=(4,7*a,-2*a),head=(8,9*a,-12*a),jaw=(-1,),FR=(0,.20,0,0),FL=(0,.10,0,0))),
  (.58,K(hips=(0,-.06,.13),spine=(4,-6*a,3*a),head=(12,-13*a,10*a),jaw=(1,),FR=(0,.20,0,0),FL=(0,.10,0,0))),(.80,K(hips=(0,-.02,.03),head=(-4,3*a,0),jaw=(8,),FR=(0,.10,.04,10))),(1,{})],None,False)
C['attack']=bite(1);C['attack2']=bite(-1)
# he heaves his forefeet off the ground and drops them
hi={1:-20,2:-18,3:-15}[STAR];up_=dict(hips=(0,-.06,-.08),turn=(hi,0,0),spine=(-4,0,0),head=(4,0,0),FR=(0,.08,.36,34),FL=(0,.10,.32,34),HR=(.03,.03,0,0),HL=(.03,.05,0,0))
C['attack3']=(1.15,[(0,{}),(.18,K(hips=(0,-.08,-.06),turn=(3,0,0),spine=(3,0,0),head=(8,0,0))),(.38,up_),(.44,{**up_,'head':(-6,0,0),'jaw':(26,)}),(.53,K(hips=(0,-.08,.06),turn=(4,0,0),spine=(5,0,0),head=(12,0,0),jaw=(6,),FR=(.02,.12,0,0),FL=(.02,.12,0,0))),(.62,K(hips=(0,-.05,.05),turn=(2,0,0),spine=(3,0,0),head=(5,0,0),FR=(.02,.12,0,0),FL=(.02,.12,0,0))),(.82,K(FR=(0,.06,.05,12),FL=(0,.06,0,0))),(1,{})],None,False)
# a toss of the head, upward, with the whole neck behind it
C['attack4']=(1.10,[(0,{}),(.24,K(hips=(0,-.07,-.09),turn=(4,-4,0),spine=(6,-8,0),head=(20,-16,-10))),(.42,K(hips=(0,-.03,.12),turn=(0,2,0),spine=(3,4,0),head=(8,4,-4),jaw=(10,),FL=(0,.12,0,0),FR=(0,.14,.05,10))),(.52,K(hips=(0,.0,.16),turn=(-4,4,0),spine=(-8,9,3),head=(-30,16,10),jaw=(24,),FL=(0,.14,0,0),FR=(0,.22,0,0))),(.68,K(hips=(0,-.01,.11),turn=(-2,3,0),spine=(-4,5,2),head=(-16,9,6),jaw=(12,),FL=(0,.12,0,0),FR=(0,.20,0,0))),(.86,K(head=(4,0,0),FR=(0,.08,.04,10))),(1,{})],None,False)
# Bones of Bronze: he rears, roars, and comes down running. His weight lands at one second and rolls down the column
def quake(u,v):
    a=ease(u,.56,.60)*(1-ease(u,.60,.84));v['hips']=v['hips']+[0,.020*a*S_(u*tau*17),0];v['wag']=v['wag']+[(-16 if STAR>1 else -8)*ease(u,.20,.42)*(1-ease(u,.50,.58)),0]
C['cast']=(1.75,[(0,{}),(.12,K(hips=(0,-.10,-.10),turn=(3,0,0),spine=(4,0,0),head=(14,0,0))),(.28,{**up_,'head':(-8,0,0),'jaw':(30,)}),(.42,{**up_,'turn':(hi*1.25,0,0),'head':(-20,0,0),'jaw':(68,)}),(.49,{**up_,'turn':(hi*1.1,0,0),'hips':(0,-.02,.06),'head':(-16,0,0),'jaw':(60,)}),(.572,K(hips=(0,-.13,.24),turn=(6,0,0),spine=(7,0,0),head=(14,0,0),jaw=(8,),FR=(.04,.28,0,0),FL=(.04,.24,0,0),HR=(0,.06,0,14),HL=(0,.08,0,14))),(.66,K(hips=(0,-.08,.22),turn=(3,0,0),spine=(4,0,0),head=(4,0,0),jaw=(16,),FR=(.04,.28,0,0),FL=(.04,.24,0,0),HR=(0,.06,0,8),HL=(0,.08,0,8))),(.82,K(hips=(0,-.04,.08),head=(-6,0,0),jaw=(10,),FR=(.02,.14,.05,12),FL=(.02,.12,0,0),HL=(0,.06,.04,12))),(1,{})],quake,False)
C['hit']=(.5,[(0,{}),(.24,K(hips=(.02,-.04,-.06),turn=(-1,-3,3),spine=(-2,-7,3),head=(-7,-14,7),jaw=(12,))),(.58,K(hips=(.01,-.02,-.02),spine=(0,-2,1),head=(2,-4,2))),(1,{})],None,False)
C['hit2']=(.55,[(0,{}),(.28,K(hips=(-.02,-.07,-.03),turn=(3,4,-3),spine=(4,6,-3),head=(9,10,-6),jaw=(4,))),(.58,K(hips=(-.01,-.03,-.01),spine=(2,2,-1),head=(5,3,-2))),(1,{})],None,False)
C['salute']=(2.4,[(0,{}),(.24,K(hips=(0,-.11,-.05),turn=(4,0,0),spine=(7,0,0),head=(18,0,0),FR=(0,.10,0,0))),(.50,K(hips=(0,-.11,-.05),turn=(4,0,0),spine=(7,0,0),head=(20,0,0),FR=(0,.10,0,0))),(.72,K(hips=(0,.0,.0),spine=(-4,0,0),head=(-16,0,0),jaw=(30,),FR=(0,.06,.03,8))),(1,{})],None,False)
C['display']=(3.0,[(0,{}),(.16,K(hips=(0,-.07,-.06),spine=(4,0,0),head=(12,0,0))),(.34,K(hips=(0,-.02,.0),spine=(-6,-6,0),head=(-24,-10,-4),jaw=(64,))),(.54,K(hips=(0,-.02,.0),spine=(-6,6,0),head=(-26,12,4),jaw=(70,))),(.70,K(spine=(-4,0,0),head=(-18,0,0),jaw=(56,))),(.80,K(hips=(0,-.05,.05),spine=(3,0,0),head=(8,0,0),jaw=(-1,),FR=(0,.08,0,0))),(1,{})],lambda u,v:v.__setitem__('wag',v['wag']+[0,(16 if STAR==1 else 7)*S_(tau*u*3)]),False)
# he grazes: he eats grass like an ox
def chew(u,v):a=ease(u,.26,.34)*(1-ease(u,.74,.82));w=S_(tau*u*8);v['jaw']=v['jaw']+a*(6+6*w);v['head']=v['head']+[0,a*2.5*S_(tau*u*8+1.),a*2*w]
C['taunt']=(2.8,[(0,{}),(.24,K(hips=(0,-.05,.02),turn=(4,0,0),spine=(9,0,0),head=(24,-8,0),FR=(.03,.10,0,0))),(.50,K(hips=(0,-.05,.02),turn=(4,0,0),spine=(9,0,0),head=(24,8,0),FR=(.03,.10,0,0))),(.70,K(spine=(0,0,0),head=(0,6,0),FR=(0,.06,0,0))),(1,{})],chew,False)
C['watch']=(3.8,[(0,{}),(.22,K(spine=(0,-8,0),head=(-3,-20,0))),(.44,K(spine=(0,-8,0),head=(3,-21,0))),(.66,K(spine=(0,8,0),head=(-3,20,0))),(.84,K(spine=(0,8,0),head=(3,21,0))),(1,{})],breathe(.6),False)
# his forelegs go, then the rest of him, and the ground takes him
fl=dict(FR=(.10,.26,0,0),FL=(.10,.20,0,0),HR=(.10,.10,0,0),HL=(.10,.14,0,0));dn={1:-.225,2:-.235,3:-.30}[STAR]
C['death']=(2.3,[(0,{}),(.12,K(hips=(0,-.03,-.05),turn=(-3,3,3),spine=(-4,5,3),head=(-18,8,5),jaw=(48,),FR=(0,.04,.06,12))),(.28,K(hips=(.02,-.08,.01),turn=(8,-2,-4),spine=(8,-3,-3),head=(10,-6,-5),jaw=(16,),FR=(.05,.16,0,0),FL=(.05,.10,0,0))),(.42,K(hips=(-.01,-.08,.01),turn=(7,2,4),spine=(6,2,3),head=(-6,5,4),jaw=(26,),FR=(.07,.20,0,0),FL=(.07,.14,0,0))),(.62,K(hips=(-.02,dn,.03),turn=(2,0,-3),spine=(3,0,-2),head=(10,-4,-6),jaw=(10,),**fl)),(.68,K(hips=(-.02,dn+.022,.03),turn=(2,0,-3),spine=(2,0,-2),head=(6,-4,-6),jaw=(12,),**fl)),(1,K(hips=(-.02,dn-.012,.03),turn=(2,0,-4),spine=(4,0,-2),head=(13,-6,-10),jaw=(6,),**fl))],None,False)
def _one(n):T,k,e,l=C[n];return n,Mv.clip(T,k,e,l)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    with ProcessPoolExecutor(4,mp_context=mp.get_context('fork')) as ex:F=dict(ex.map(_one,sys.argv[2].split(',') if len(sys.argv)>2 else list(C)))
    write(tag,C,F,J,slide=[])
