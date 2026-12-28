# How the Ibex of Almaqah moves: python ibex_moves.py STAR [clip,clip]. A mountain goat's fight: up on the hind legs, and down with both horns.
import sys,os,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from cattle_moves import *
STAR=int(sys.argv[1]);tag=f'x{STAR}';I=json.load(open(tag+'.json'));Bn=json.load(open(tag+'-bones.json'))
class P_:pass
P=P_();P.B=Bn['order'];P.UP=Bn['up'];P.J={k:np.array(v) for k,v in I['joints'].items()}
C=clips();e={}
C['walk']=(.92,[(0,{}),(1,{})],gait(duty=.60,st=.44,bob=1.6),True)
# up on his hind legs, neck bent, and down with the whole of him behind the horns
up=dict(hips=(0,-.02,-.10),turn=(-46,0,0),spine=(-8,0,0),head=(4,0,0),jaw=(4,),FR=(0,.62,.90,6),FL=(0,.54,.66,14))
C['attack4']=(1.25,[(0,{}),(.17,dict(hips=(0,-.14,-.12),turn=(5,0,0),spine=(7,0,0),head=(22,0,0))),(.36,up),(.44,{**up,'turn':(-48,0,0),'head':(14,0,0),'hips':(0,.01,-.04)}),(.54,dict(hips=(0,-.11,.26),turn=(5,0,0),spine=(9,0,0),head=(40,0,0),FR=(.03,.34,0,0),FL=(.03,.26,0,0),HR=(0,.05,0,12),HL=(0,.09,0,10))),(.64,dict(hips=(0,-.10,.20),turn=(4,0,0),spine=(7,0,0),head=(30,0,4),FR=(.03,.34,0,0),FL=(.03,.26,0,0),HR=(0,.05,0,8),HL=(0,.09,0,6))),(.82,dict(head=(-8,0,0),jaw=(6,),FR=(0,.14,.06,14),FL=(0,.06,0,0))),(1,{})],None,False)
# High Ground: he gathers, goes up, leaves the ground altogether and lands on them
C['cast']=(1.7,[(0,{}),(.12,dict(hips=(0,-.08,-.08),head=(-10,0,0),jaw=(8,),FR=(0,.06,.05,18))),(.26,dict(hips=(0,-.12,-.14),turn=(6,0,0),spine=(8,0,0),head=(20,0,0),FR=(.03,.0,0,0),FL=(.03,-.05,0,0))),(.40,dict(hips=(0,.0,-.10),turn=(-52,0,0),spine=(-9,0,0),head=(0,0,0),jaw=(8,),FR=(0,.62,.98,6),FL=(0,.54,.76,14))),(.47,dict(hips=(0,.03,-.07),turn=(-54,0,0),spine=(-9,0,0),head=(8,0,0),jaw=(6,),FR=(0,.66,1.0,0),FL=(0,.58,.80,8))),
    (.535,dict(hips=(0,.20,.22),turn=(-20,0,0),spine=(2,0,0),head=(32,0,0),FR=(0,.62,.44,8),FL=(0,.54,.34,14),HR=(0,.06,.18,40),HL=(0,.02,.16,44))),(.588,dict(hips=(0,-.12,.34),turn=(7,0,0),spine=(10,0,0),head=(42,0,0),FR=(.05,.40,0,0),FL=(.05,.32,0,0),HR=(0,.20,.02,16),HL=(0,.24,.0,14))),(.67,dict(hips=(0,-.14,.30),turn=(6,0,0),spine=(9,0,0),head=(34,0,3),FR=(.05,.40,0,0),FL=(.05,.32,0,0),HR=(0,.20,0,6),HL=(0,.24,0,4))),(.80,dict(hips=(0,-.04,.14),head=(-12,6,0),jaw=(12,),FR=(.03,.22,.06,14),FL=(.04,.24,0,0),HR=(0,.10,0,0),HL=(0,.14,0,0))),(1,{})],None,False)
# he stands up on the high ground and shows what he carries
C['display']=(2.8,[(0,{}),(.14,dict(hips=(0,-.15,-.10),turn=(4,0,0),head=(20,0,0))),(.30,{**up,'head':(-8,0,0),'jaw':(14,)}),(.42,{**up,'turn':(-48,4,0),'head':(-10,14,6),'jaw':(16,),'FR':(0,.70,1.05,-6)}),(.54,{**up,'turn':(-46,-4,0),'head':(-8,-14,-6),'jaw':(12,),'FL':(0,.70,1.03,-6)}),(.66,dict(hips=(0,-.13,.06),turn=(5,0,0),spine=(7,0,0),head=(20,0,0),FR=(.03,.14,0,0),FL=(.03,.08,0,0))),(.82,dict(head=(-16,0,0),jaw=(10,),FR=(.03,.12,0,0),FL=(.03,.08,0,0))),(1,{})],None,False)
# wide horns: he goes down with his chin tucked and his head half up, so that they rest on the ground
if STAR>1:
    T,K,E_,l=C['death'];C['death']=(T,[(t,{**k,'head':(k['head'][0]-4,k['head'][1],k['head'][2]*({2:.80,3:.52}[STAR]))} if 'head' in k and t>.5 else k) for t,k in K],E_,l)
# his neck is longer too: at the blow his head goes further down, so that the horns lead
if STAR>1:
    for n_ in ('attack4','cast'):T,K,E_,l=C[n_];C[n_]=(T,[(t,{**k,'head':(k['head'][0]+16,*k['head'][1:])} if k.get('head',(0,))[0]>=30 else k) for t,k in K],E_,l)
# his legs are long, so he has further to fall
T,K,E_,l=C['death'];C['death']=(T,[(t,{**k,'hips':(k['hips'][0],k['hips'][1]-Bn['rise']*min(1,max(0,-k['hips'][1]-.12)/.55),k['hips'][2])} if 'hips' in k else k) for t,k in K],E_,l)
if __name__=='__main__':
    M=mover(P,Bn['tip'],Bn['muzzle']);write(tag,C,run(M,C,sys.argv[2].split(',') if len(sys.argv)>2 else None),P.J,slide=[])
