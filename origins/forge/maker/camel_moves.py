# How the Caravan Camel moves: python camel_moves.py STAR [clip,clip]. It paces, both legs of a side together; it stamps, swings its long neck, and at the last it kneels, as camels do to be unloaded.
import sys,os,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from cattle_moves import *
STAR=int(sys.argv[1]);tag=f'k{STAR}';I=json.load(open(tag+'.json'));Bn=json.load(open(tag+'-bones.json'))
class P_:pass
P=P_();P.B=Bn['order'];P.UP=Bn['up'];P.J={k:np.array(v) for k,v in I['joints'].items()}
C=clips()
pace=gait(duty=.62,st=.50,order=(('HL',0),('FL',.10),('HR',.5),('FR',.60)),bob=1.5)
def walk(u,v):pace(u,v);v['head']=v['head']+[4*S_(2*tau*u+2.),0,0];v['turn']=v['turn']*[1,1,1.35]
C['walk']=({1:1.05,2:1.15,3:1.30}[STAR],[(0,{}),(1,{})],walk,True)
# a forefoot lifted high and stamped: the road shakes where the enemy stands
stamp=lambda a,b,o:(1.1,[(0,{}),(.20,dict(hips=(0,-.05,-.10),turn=(-3,2*a,-2*a),spine=(-3,5*a,0),head=(-14,8*a,0),jaw=(3,),**{b:(.02,.10,.34,58)})),(.36,dict(hips=(0,-.02,-.10),turn=(-9,3*a,-2*a),spine=(-5,6*a,0),head=(-20,10*a,0),jaw=(8,),**{b:(.03,.24,.60,40)})),
    (.52,dict(hips=(0,-.09,.10),turn=(4,-2*a,0),spine=(6,-3*a,0),head=(22,-4*a,0),jaw=(4,),**{b:(.03,.24,0,0),o:(.02,.03,0,0)})),(.62,dict(hips=(0,-.08,.08),turn=(3,-2*a,0),spine=(4,-2*a,0),head=(16,-3*a,0),**{b:(.03,.24,0,0),o:(.02,.03,0,0)})),(.80,dict(head=(-7,0,0),jaw=(6,),**{b:(.02,.10,.05,14)})),(1,{})],None,False)
C['attack']=stamp(1,'FR','FL');C['attack2']=stamp(-1,'FL','FR')
# the neck drawn back like a whip, and thrown forward with a bellow
C['attack3']=(1.1,[(0,{}),(.24,dict(hips=(0,-.05,-.16),turn=(-4,-3,0),spine=(-7,-10,0),head=(-26,-20,-6),jaw=(2,),FR=(0,-.04,0,0))),(.40,dict(hips=(0,-.06,-.10),turn=(-3,-3,0),spine=(-7,-9,0),head=(-28,-18,-6),jaw=(6,),FR=(.02,.10,.10,26))),(.54,dict(hips=(0,-.07,.20),turn=(3,2,0),spine=(9,5,0),head=(27,8,3),jaw=(26,),FR=(.03,.24,0,0),FL=(.02,.10,0,0))),(.66,dict(hips=(0,-.06,.17),turn=(2,2,0),spine=(7,5,0),head=(20,9,4),jaw=(22,),FR=(.03,.24,0,0),FL=(.02,.10,0,0))),(.84,dict(head=(-6,2,0),jaw=(5,),FR=(.02,.10,.04,12))),(1,{})],None,False)
hi={1:-30,2:-24,3:-17}[STAR];lf=-hi/34      # the more it carries, the less it rears
up=dict(hips=(0,-.04,-.10),turn=(hi,0,0),spine=(-7,0,0),head=(-8,0,0),jaw=(14,),FR=(.0,.18,.78*lf,56),FL=(.0,.08,.70*lf,60))
C['attack4']=(1.25,[(0,{}),(.18,dict(hips=(0,-.13,-.10),turn=(4,0,0),spine=(5,0,0),head=(12,0,0))),(.38,up),(.44,{**up,'head':(-2,0,0)}),(.54,dict(hips=(0,-.12,.12),turn=(5,0,0),spine=(8,0,0),head=(24,0,0),FR=(.05,.22,0,0),FL=(.05,.16,0,0))),(.66,dict(hips=(0,-.10,.09),turn=(4,0,0),spine=(5,0,0),head=(16,0,0),FR=(.05,.22,0,0),FL=(.05,.16,0,0))),(.84,dict(head=(-6,0,0),jaw=(5,),FR=(.03,.10,.05,14),FL=(.03,.08,0,0))),(1,{})],None,False)
# Next Well: it smells water, one way and then the other; then stamps, and the well opens. The stamp lands at one second
def call(u,v):a=smooth_(u,.64,.70)*(1-smooth_(u,.86,.95));v['head']=v['head']+[1.2*a*S_(u*74),.8*a*S_(u*59),0];v['jaw']=v['jaw']+2.*a*S_(u*83)
C['cast']=(1.7,[(0,{}),(.13,dict(hips=(0,-.02,-.05),turn=(0,3,0),spine=(-4,8,0),head=(-22,22,4),jaw=(6,))),(.27,dict(hips=(0,-.02,-.05),turn=(0,-3,0),spine=(-4,-8,0),head=(-22,-22,-4),jaw=(6,))),(.36,dict(hips=(0,-.12,-.10),turn=(4,0,0),spine=(4,0,0),head=(10,0,0))),(.49,up),(.588,dict(hips=(0,-.14,.10),turn=(5,0,0),spine=(8,0,0),head=(26,0,0),jaw=(4,),FR=(.07,.18,0,0),FL=(.07,.14,0,0))),(.67,dict(hips=(0,-.10,.04),turn=(2,0,0),spine=(-2,0,0),head=(-6,0,0),jaw=(12,),FR=(.07,.18,0,0),FL=(.07,.14,0,0))),
    (.75,dict(hips=(0,-.06,.0),spine=(-6,0,0),head=(-26,6,0),jaw=(24,),FR=(.05,.14,0,0),FL=(.05,.10,0,0))),(.85,dict(hips=(0,-.06,.0),spine=(-6,0,0),head=(-27,-6,0),jaw=(22,),FR=(.05,.14,0,0),FL=(.05,.10,0,0))),(.93,dict(head=(-6,0,0),jaw=(5,),FR=(.03,.08,.05,14))),(1,{})],call,False)
C['display']=(2.8,[(0,{}),(.14,dict(hips=(0,-.12,-.06),turn=(3,0,0),head=(12,0,0))),(.30,up),(.40,{**up,'head':(-14,10,0),'jaw':(22,)}),(.50,{**up,'head':(-14,-10,0),'jaw':(20,)}),(.62,dict(hips=(0,-.12,.08),turn=(5,0,0),spine=(6,0,0),head=(18,0,0),FR=(.04,.12,0,0),FL=(.04,.08,0,0))),(.80,dict(spine=(-4,0,0),head=(-22,0,0),jaw=(16,),FR=(.03,.10,0,0),FL=(.03,.06,0,0))),(1,{})],None,False)
# down on its knees, then on its hocks, and then the long neck lies along the sand
low=dict(FR=(.02,-.16,.0,68),FL=(.02,-.20,.0,70),HR=(.05,.26,.0,10),HL=(.05,.22,.0,10))
C['death']=(2.2,[(0,{}),(.10,dict(hips=(0,-.03,-.06),turn=(-4,3,2),spine=(-5,6,3),head=(-20,12,6),jaw=(20,),FR=(.02,.06,.10,22))),(.28,dict(hips=(0,-.30,.02),turn=(20,1,1),spine=(3,2,2),head=(6,4,3),jaw=(10,),FR=(.02,-.20,.02,66),FL=(.02,-.16,.02,62),grip=(1,))),(.40,dict(hips=(0,-.36,-.02),turn=(21,0,-1),spine=(-2,-2,0),head=(-16,-6,0),jaw=(18,),FR=(.02,-.18,.0,68),FL=(.02,-.20,.0,70),grip=(1,))),
    (.58,dict(hips=(0,-.76,-.04),turn=(2,0,-2),spine=(2,-2,0),head=(8,-6,-2),jaw=(8,),**low,grip=(1,))),(.64,dict(hips=(0,-.73,-.04),turn=(2,0,-2),spine=(2,-3,0),head=(14,-8,-3),jaw=(6,),**low,grip=(1,))),(.82,dict(hips=(0,-.77,-.04),turn=(2,0,-3),spine=(8,-6,-2),head=(66,-14,-10),jaw=(5,),**low,grip=(1,))),(.87,dict(hips=(0,-.76,-.04),turn=(2,0,-3),spine=(8,-6,-2),head=(62,-14,-10),jaw=(7,),**low,grip=(1,))),(1,dict(hips=(0,-.78,-.04),turn=(2,0,-3),spine=(8,-6,-2),head=(68,-15,-12),jaw=(5,),**low,grip=(1,)))],None,False)
if __name__=='__main__':
    J=P.J;more=[]
    if 'bell_1' in J:more.append(dict(bones=['bell_1'],tip=tuple(J['bell_1']+[0,-.2,0]),k=[420],c=8,g=6,lim=[30]))
    if 'canopy' in J:
        more.append(dict(bones=['canopy'],tip=tuple(J['canopy']+[0,1.1,0]),k=[1100],c=15,g=0,lim=[6]))
        for i in range(1,5):more.append(dict(bones=[f'lamp_{i}'],tip=tuple(J[f'lamp_{i}']+[0,-.32,0]),k=[260],c=5,g=8,lim=[26]))
    M=mover(P,Bn['tip'],Bn['muzzle'],more)
    write(tag,C,run(M,C,sys.argv[2].split(',') if len(sys.argv)>2 else None),J,slide=[])
