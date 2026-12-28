# How the Bull of Heaven moves: python bull_moves.py STAR [clip,clip]
import sys,os,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from cattle_moves import *
STAR=int(sys.argv[1]);tag=f'b{STAR}';I=json.load(open(tag+'.json'));Bn=json.load(open(tag+'-bones.json'))
class P_:pass
P=P_();P.B=Bn['order'];P.UP=Bn['up'];P.J={k:np.array(v) for k,v in I['joints'].items()}
C=clips()
# Drink the River: he plants himself, puts his muzzle to the ground and draws in three long pulls, then bites and throws his head up. The bite lands at one second
def gulp(u,v):
    for i,t in enumerate((.20,.33,.46)):a=np.exp(-((u-t)/.030)**2);v['jaw']=v['jaw']+13*a;v['head']=v['head']+[-6*a,0,0];v['spine']=v['spine']+[2.5*a,0,0];v['hips']=v['hips']+[0,-.012*a,-.02*a]
C['cast']=(1.7,[(0,{}),(.13,dict(hips=(0,-.15,-.10),turn=(7,0,0),spine=(12,0,0),head=(14,0,0),jaw=(4,),FR=(.10,.10,0,0),FL=(.10,.04,0,0),HR=(.03,-.04,0,0),HL=(.03,.02,0,0))),(.48,dict(hips=(0,-.18,-.14),turn=(8,0,0),spine=(14,0,0),head=(12,0,0),jaw=(8,),FR=(.10,.10,0,0),FL=(.10,.04,0,0),HR=(.03,-.04,0,0),HL=(.03,.02,0,0))),(.54,dict(hips=(0,-.12,.06),turn=(0,0,0),spine=(4,0,0),head=(-14,0,0),jaw=(27,),FR=(.10,.16,.04,10),FL=(.10,.04,0,0))),
    (.588,dict(hips=(0,-.06,.24),turn=(1,0,0),spine=(3,0,0),head=(6,0,0),jaw=(-3,),FR=(.08,.30,0,0),FL=(.08,.14,0,0))),(.66,dict(hips=(0,-.06,.18),turn=(-3,0,0),spine=(-4,8,0),head=(-20,20,-12),jaw=(-2,),FR=(.08,.30,0,0),FL=(.08,.14,0,0))),(.74,dict(hips=(0,-.04,.10),turn=(-5,0,0),spine=(-9,-6,0),head=(-36,-14,8),jaw=(3,),FR=(.08,.30,0,0),FL=(.08,.14,0,0))),(.86,dict(hips=(0,-.02,.04),spine=(-3,0,0),head=(-16,0,0),jaw=(8,),FR=(.03,.12,.05,16),FL=(.04,.04,0,0))),(1,{})],gulp,False)
if __name__=='__main__':write(tag,C,run(mover(P,Bn['tip'],Bn['muzzle']),C,sys.argv[2].split(',') if len(sys.argv)>2 else None),P.J,slide=[b for b in P.B if b.startswith('crack')])
