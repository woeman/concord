# How the Lion of the Tombs moves: a heavy animal that is also a statue. python lion_moves.py STAR [clip,clip]
import sys,os,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from prowl import *
STAR=int(sys.argv[1]);tag=f'n{STAR}';I=json.load(open(tag+'.json'));Bn=json.load(open(tag+'-bones.json'))
class P_:pass
P=P_();P.B=Bn['order'];P.UP=Bn['up'];P.J={k:np.array(v) for k,v in I['joints'].items()};J=P.J
slow={1:1.,2:1.,3:1.}[STAR]
Mv=Prowler(P,[dict(bones=[f'tail_{i}' for i in range(1,6)],tip=(0,.36,-1.56),k=[300,210,150,110,90],c=9,g=1.2,lim=[38,44,50,55,60],hit=[('hind_L_2','hind_L_3',.06),('hind_R_2','hind_R_3',.06)],r=.03)],
  dict(head=(4,0,0),wing=(-7,8,-6),FR=(0,.03,0,0),FL=(0,-.05,0,0),HR=(0,-.05,0,0),HL=(0,.04,0,0)))
S_=np.sin;tau=2*np.pi
def breathe(n=1,a=1.):
    def f(u,v):w=S_(tau*u*n);v['hips']=v['hips']+[0,-.006*a*(1+w)*.5,0];v['spine']=v['spine']+[1.2*a*w,0,0];v['jaw']=v['jaw']+1.5*a*(1+w);v['wing']=v['wing']+[2.0*a*w,0,1.5*a*S_(tau*u*n-.6)]
    return f
def sway(n,a):      # the tail is led by the hips' own small turn
    b=breathe(1)
    def f(u,v):b(u,v);v['turn']=v['turn']+[0,a*S_(tau*u*n),0];v['spine']=v['spine']+[0,-a*S_(tau*u*n),0]
    return f
def walk(u,v):
    duty=.64;st=.40
    for L,ph in (('HL',0),('FL',.22),('HR',.5),('FR',.72)):
        x=(u-ph)%1;y=np.zeros(4)
        if x<duty:q=x/duty;y[1]=st*(.5-q);y[3]=10*smooth_(q,.72,1)
        else:q=(x-duty)/(1-duty);e=q*q*(3-2*q);y[1]=st*(e-.5);y[2]=(.105 if L[0]=='F' else .085)*np.sin(np.pi*q)**1.2;y[3]=(34 if L[0]=='F' else 24)*np.sin(np.pi*min(1,q*1.15))*(1-q)
        y[0]=-.035;v[L]=y
    v['hips']=np.array([.012*S_(tau*(u+.05)),-.022+.010*np.cos(2*tau*u),0]);v['turn']=np.array([.8*S_(2*tau*u),4*S_(tau*(u-.1)),2.4*S_(tau*(u+.02))]);v['spine']=np.array([1.2*S_(2*tau*u+1.),-7*S_(tau*(u-.1)),-3.6*S_(tau*(u+.02))]);v['head']=np.array([7+2.2*S_(2*tau*u+.6),-1.5*S_(tau*u),0]);v['wing']=np.array([-9+2.5*S_(2*tau*u),9,-6+3*S_(2*tau*u-.7)])
smooth_=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
C={}
C['idle']=(5.2,[(0,{}),(.30,dict(head=(3,-10,0))),(.52,dict(head=(5,9,1),hips=(.008,0,0))),(.75,dict(head=(4,6,0))),(1,{})],sway(2,2.2),True)
C['walk']=(1.05,[(0,{}),(1,{})],walk,True)
SW=lambda a,b:(1.1,[(0,{}),(.20,dict(hips=(0,-.05,-.10),turn=(-3,0,0),spine=(-3,-12*a,-5*a),head=(-4,-16*a,-6*a),jaw=(6,),wing=(16,-4,8),**{b:(.16,-.02,.42,40)})),(.33,dict(hips=(0,.0,.02),turn=(-4,2*a,0),spine=(-3,-14*a,-6*a),head=(0,-16*a,-8*a),jaw=(14,),wing=(22,-6,10),**{b:(.26,.16,.62,10)})),
   (.44,dict(hips=(0,-.05,.17),turn=(2,2*a,0),spine=(6,14*a,6*a),head=(10,12*a,6*a),jaw=(17,),wing=(-14,16,-12),**{b:(-.20,.40,.26,-16)})),(.56,dict(hips=(0,-.05,.15),turn=(2,2*a,0),spine=(5,17*a,6*a),head=(10,14*a,5*a),jaw=(10,),wing=(-14,14,-10),**{b:(-.30,.26,.05,0)})),(.76,dict(hips=(0,-.02,.04),spine=(1,4*a,1*a),head=(6,2*a,0),**{b:(-.08,.12,.07,16)})),(1,{})],None,False)
C['attack']=SW(1,'FR');C['attack2']=SW(-1,'FL')
C['attack3']=(1.0,[(0,{}),(.24,dict(hips=(0,-.10,-.16),turn=(3,0,0),spine=(4,0,0),head=(6,0,0),jaw=(4,),wing=(12,4,6),HR=(0,-.05,0,0))),(.40,dict(hips=(0,-.06,.20),turn=(0,0,0),spine=(4,6,-6),head=(-6,8,-16),jaw=(26,),wing=(-6,18,-8),FL=(0,.16,.0,0),FR=(0,.10,.05,8))),(.47,dict(hips=(0,-.07,.25),spine=(8,6,-6),head=(12,8,-16),jaw=(-7,),FL=(0,.18,0,0),FR=(0,.14,0,0))),(.58,dict(hips=(0,-.06,.16),spine=(4,-8,6),head=(12,-16,14),jaw=(-7,))),(.68,dict(hips=(0,-.05,.10),spine=(3,6,-3),head=(8,12,-8),jaw=(-2,),FL=(0,.10,.0,0),FR=(0,.08,0,0))),(1,{})],None,False)
C['attack4']=(1.25,[(0,{}),(.18,dict(hips=(0,-.12,-.10),turn=(4,0,0),spine=(6,0,0),head=(8,0,0),wing=(-12,12,-6))),(.38,dict(hips=(0,-.02,-.12),turn=(-40,0,0),spine=(-14,0,0),head=(-16,0,0),jaw=(20,),wing=(24,-10,14),FR=(.05,.22,.84,46),FL=(.05,.10,.76,52))),(.44,dict(hips=(0,.0,-.08),turn=(-42,0,0),spine=(-14,0,0),head=(-10,0,0),jaw=(24,),wing=(26,-12,14),FR=(.05,.32,.90,30),FL=(.05,.22,.84,34))),
   (.54,dict(hips=(0,-.07,.10),turn=(4,0,0),spine=(9,0,0),head=(16,0,0),jaw=(16,),wing=(-24,14,-14),FR=(.03,.26,0,0),FL=(.03,.20,0,0))),(.66,dict(hips=(0,-.09,.08),turn=(3,0,0),spine=(7,0,0),head=(14,0,0),jaw=(8,),FR=(.03,.26,0,0),FL=(.03,.20,0,0))),(.84,dict(FR=(0,.10,.05,10),FL=(0,.02,0,0))),(1,{})],None,False)
# Out of the Cliff: he gathers, goes up with his wings open, and comes down with all four paws and the hill behind him
C['cast']=(1.7,[(0,{}),(.17,dict(hips=(0,-.24,-.14),turn=(2,0,0),spine=(4,0,0),head=(2,0,0),jaw=(3,),wing=(-20,18,-10),FR=(.03,.04,0,0),FL=(.03,-.02,0,0))),(.22,dict(hips=(0,-.25,-.15),turn=(1,0,0),spine=(2,0,0),head=(-4,0,0),wing=(-22,18,-10),grip=(1,))),(.32,dict(hips=(0,.20,.05),turn=(-30,0,0),spine=(-8,0,0),head=(-26,0,0),jaw=(20,),wing=(18,-6,10),FR=(.03,.18,.55,40),FL=(.03,.08,.50,46),HR=(0,-.10,.0,24),HL=(0,-.06,.0,24),grip=(.9,))),(.42,dict(hips=(0,.62,.10),turn=(-14,0,0),spine=(-4,0,0),head=(-8,0,0),jaw=(26,),wing=(26,-12,16),FR=(.02,.20,.18,30),FL=(.02,.14,.14,34),HR=(0,-.16,.10,30),HL=(0,-.10,.10,30),grip=(0,))),
   (.50,dict(hips=(0,.55,.12),turn=(12,0,0),spine=(6,0,0),head=(12,0,0),jaw=(26,),wing=(6,4,2),FR=(.04,.20,.06,0),FL=(.04,.20,.06,0),HR=(0,.10,.14,10),HL=(0,.12,.14,10),grip=(0,))),(.588,dict(hips=(0,-.17,.06),turn=(3,0,0),spine=(8,0,0),head=(14,0,0),jaw=(18,),wing=(-30,16,-16),FR=(.05,.10,0,0),FL=(.05,.10,0,0),HR=(.02,.05,0,0),HL=(.02,.06,0,0),grip=(1,))),(.66,dict(hips=(0,-.19,.05),turn=(3,0,0),spine=(8,0,0),head=(8,0,0),jaw=(10,),wing=(-28,16,-14),grip=(1,))),(.80,dict(hips=(0,-.06,.02),head=(-8,0,0),jaw=(24,),spine=(-2,0,0),wing=(6,0,4),FR=(.05,.10,0,0),FL=(.05,.10,0,0),HR=(.02,.05,0,0),HL=(.02,.06,0,0))),(.92,dict(FR=(.02,.06,.03,8),HL=(.0,.05,.02,6))),(1,{})],None,False)
C['hit']=(.5,[(0,{}),(.24,dict(hips=(.02,-.05,-.08),turn=(-2,-4,4),spine=(-3,-10,5),head=(-6,-20,10),jaw=(14,),wing=(8,8,6))),(.55,dict(hips=(.01,-.03,-.03),spine=(-1,-3,1),head=(2,-6,3),jaw=(6,))),(1,{})],None,False)
C['hit2']=(.55,[(0,{}),(.28,dict(hips=(-.02,-.09,-.05),turn=(3,4,-4),spine=(7,9,-5),head=(24,14,-8),jaw=(4,),wing=(-10,14,-8))),(.55,dict(hips=(-.01,-.05,-.02),spine=(3,3,-1),head=(12,5,-3))),(1,{})],None,False)
C['salute']=(2.2,[(0,{}),(.32,dict(hips=(0,-.02,-.12),turn=(13,0,0),spine=(10,0,0),head=(30,0,0),FR=(0,.26,0,0),FL=(-.02,-.16,.0,24),wing=(-20,14,-10))),(.62,dict(hips=(0,-.02,-.12),turn=(13,0,0),spine=(10,0,0),head=(32,0,0),FR=(0,.26,0,0),FL=(-.02,-.16,.0,24),wing=(-21,14,-10))),(.84,dict(head=(-6,0,0),wing=(6,0,4),FR=(0,.08,.03,6))),(1,{})],None,False)
C['display']=(2.8,[(0,{}),(.14,dict(hips=(0,-.12,-.06),turn=(3,0,0),head=(10,0,0),wing=(-18,14,-10))),(.32,dict(hips=(0,-.01,-.14),turn=(-38,0,0),spine=(-12,0,0),head=(-28,0,0),jaw=(26,),wing=(24,-12,16),FR=(.05,.16,.80,50),FL=(.05,.04,.70,56))),(.44,dict(turn=(-39,3,0),head=(-30,8,0),jaw=(28,),wing=(14,-6,6),FR=(.05,.24,.86,30),FL=(.05,.08,.72,56))),(.56,dict(hips=(0,-.01,-.14),turn=(-38,-3,0),spine=(-12,0,0),head=(-28,-8,0),jaw=(27,),wing=(26,-12,16),FR=(.05,.14,.76,52),FL=(.05,.20,.84,34))),(.70,dict(hips=(0,-.09,.04),turn=(3,0,0),spine=(6,0,0),head=(8,0,0),jaw=(8,),wing=(-20,12,-12),FR=(.03,.12,0,0),FL=(.03,.08,0,0))),(.86,dict(head=(-5,0,0),FR=(0,.05,.03,8))),(1,{})],None,False)
def roar(u,v):a=smooth_(u,.24,.34)*(1-smooth_(u,.72,.84));v['head']=v['head']+[1.3*a*S_(u*88),1.0*a*S_(u*71),0];v['jaw']=v['jaw']+1.6*a*S_(u*97)
C['taunt']=(2.0,[(0,{}),(.18,dict(hips=(0,-.05,-.06),spine=(-3,0,0),head=(-14,0,0),jaw=(2,),wing=(14,0,8))),(.34,dict(hips=(0,-.04,.06),turn=(1,0,0),spine=(5,0,0),head=(10,-8,0),jaw=(29,),wing=(20,-10,14),FR=(.02,.12,0,0))),(.68,dict(hips=(0,-.04,.06),turn=(1,0,0),spine=(5,0,0),head=(8,12,0),jaw=(28,),wing=(18,-10,12),FR=(.02,.12,0,0))),(.84,dict(head=(6,2,0),jaw=(3,),FR=(.01,.07,.03,8))),(1,{})],roar,False)
C['watch']=(3.3,[(0,{}),(.20,dict(spine=(0,-12,0),head=(-2,-46,2),hips=(-.01,-.01,0))),(.40,dict(spine=(0,-12,0),head=(-4,-48,2),hips=(-.01,-.01,0))),(.62,dict(spine=(0,12,0),head=(-2,46,-2),hips=(.01,-.01,0))),(.80,dict(spine=(0,12,0),head=(0,46,-2),hips=(.01,-.01,0))),(1,{})],breathe(1),False)
# his forelegs go, he tries once to rise, and he rolls on his side and is stone again
C['death']=(2.0,[(0,{}),(.12,dict(hips=(0,-.04,-.10),turn=(-8,4,2),spine=(-10,8,4),head=(-28,10,6),jaw=(26,),wing=(20,-6,12),FR=(.02,.10,.16,20))),(.30,dict(hips=(0,-.16,.02),turn=(16,2,2),spine=(10,2,4),head=(26,4,6),jaw=(8,),wing=(-14,14,-10),FR=(.04,-.22,.02,58),FL=(.04,-.12,.02,54))),(.44,dict(hips=(0,-.10,-.02),turn=(7,0,0),spine=(2,-2,0),head=(-8,-4,0),jaw=(20,),wing=(4,6,0),FR=(.04,.06,.0,10),FL=(.04,-.10,.02,48),grip=(1,))),
   (.58,dict(hips=(-.10,-.34,.0),turn=(6,-6,-34),spine=(6,-4,-12),head=(18,-10,-24),jaw=(12,),wing=(18,12,4),FR=(.0,-.04,.02,30),FL=(.10,.08,.05,16),HR=(.0,.0,.02,16),HL=(.05,.06,.03,10),grip=(.55,))),
   (.72,dict(hips=(-.24,-.655,.0),turn=(0,-8,-84),spine=(2,-4,-3),head=(8,-14,-86),jaw=(9,),wing=(30,14,8),FR=(-.03,.10,.03,10),FL=(-.08,.22,.02,14),HR=(-.03,.12,.03,8),HL=(-.08,-.02,.03,12),grip=(0,))),(.78,dict(hips=(-.24,-.635,.0),turn=(0,-8,-82),head=(4,-16,-80),grip=(0,))),(1,dict(hips=(-.24,-.66,.0),turn=(0,-8,-85),spine=(2,-4,-2),head=(10,-14,-88),jaw=(7,),wing=(36,14,10),FR=(-.03,.12,.03,14),FL=(-.10,.26,.0,18),HR=(-.03,.14,.03,10),HL=(-.10,.02,.02,14),grip=(0,)))],None,False)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    def one(n):T,k,e,l=C[n];return n,Mv.clip(T,k,e,l)
    with ProcessPoolExecutor(4,mp_context=mp.get_context('fork')) as ex:write(tag,C,dict(ex.map(one,sys.argv[2].split(',') if len(sys.argv)>2 else list(C))),J)
