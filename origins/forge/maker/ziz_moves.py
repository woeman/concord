# How the Ziz moves: python ziz_moves.py STAR [clip,clip]
# One star: a heron, slow and exact, then a stab. Two: new out of the egg and delighted with its wings. Three: too big to hurry; the sea heaves, ships go round, and one wing is day and the other night.
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from flock import *;from ziz_shape import spec,SHIPS
STAR=int(sys.argv[1]);tag=f'z{STAR}';S=spec(STAR);k1,k2,GIANT=[STAR==i for i in (1,2,3)]
STAND={1:dict(hips=(0,-.012,0),wL=(2,-4,0,.97,0,0),wR=(2,-4,0,.97,0,0),body=(0,0,0),head=(6,-14,0),fL=(0,.03,0,6,0),fR=(0,-.06,0,6,0)),
       2:dict(hips=(0,-.012,0),wL=(24,-20,8,.12,-4,-2),wR=(20,-20,8,.10,-4,-2),body=(2,0,0),head=(8,-14,0),fL=(.01,.05,0,8,0),fR=(.01,-.05,0,8,0),fan=(6,)),
       3:dict(hips=(0,0,0),wL=(54,-14,6,.90,4,-6),wR=(30,-14,6,.02,6,4),body=(2,0,0),head=(20,-16,0),fL=(0,0,0,0,0),fR=(0,0,0,0,0),fan=(4,))}[STAR]
def extra(s,v,G,X,put):
    a=v['aux']      # how far the ships have sailed (whole tides: out and back), swell (whole turns), how far the stars have spun, how deep what he stands in has sunk
    q=np.eye(3);d=float(a[3]);w=tau*float(a[1])
    if k1:X['pool']=np.array([0,d,0]);G['pool']=q
    if k2:X['egg']=np.array([0,d,0]);G['egg']=q
    c=G['head'];put('crest_1',c@eu((4*S_(w)+.25*float(v['jaw'][0]),0,3*S_(w+1))));put('crest_2',G['crest_1']@eu((7*S_(w-.9),0,5*S_(w))))
    if GIANT:
        X['sea']=np.array([0,d+.004*S_(w),0]);G['sea']=q;X['foam']=np.array([0,d+.020*S_(w)-.012,0]);G['foam']=q;put('stars',c@eu((0,0,90*float(a[2]))))
        for i,(an,R_,k) in enumerate(SHIPS):
            tt=DEG(15)*S_(tau*float(a[0])+0*i);Y=eu((0,-np.degrees(tt),0));p=DEG(an)+tt;ti=np.array([np.cos(p),0,np.sin(p)]);G[f'ship_{i+1}']=eu((0,0,0))@Rt.from_rotvec(ti*DEG(7*S_(w*1+i*2))).as_matrix()@Y;c0=np.array([np.cos(p)*R_,.040,np.sin(p)*R_]);X[f'ship_{i+1}']=X['sea']+c0+np.array([0,.010*S_(w+i*2+1),0])-G[f'ship_{i+1}']@(np.array([np.cos(DEG(an))*R_,.040,np.sin(DEG(an))*R_])-s.J[f'ship_{i+1}'])
M=flock(tag,S,STAND,extra=extra,**(dict(flank=(82,4,4,40,.105,-.02)) if k1 else dict(flank=(24,0,0),folded=dict(arm=(-44,24,-118),fan=(-152,-147,-142,-134,-126))) if GIANT else {}));A=M.pose;C={}
def sail(n=2,turns=1.,spin=0.):return lambda u,v:add(v,aux=(turns*u,n*u,spin*u,0))
def alive(n=2,a=1.,swell=2,turns=1.,amp=6,spin=1.):
    f=[breathe(n,a),sail(swell,turns,spin)]
    if STAR>1:f.append(lambda u,v:flap(v,u*n,amp if k2 else amp*.5,.0))
    return both(*f)
L_=lambda w,r=None:dict(wL=w,wR=r or w)
op=.97 if k1 else .26 if k2 else 0      # how folded his wings are at rest: a stroke opens them first
W=lambda ra,fw=0,tw=0,fo=0.,be=0,fx=0:(ra,fw,tw,-op+fo if op else fo,be,fx)      # an opened wing
C['idle']=(6.,[(0,{}),(1,{})],both(alive(2),glance([(.0,0,0,0),(.14,4,26,5),(.27,-2,34,-4),(.44,8,2,3),(.60,-2,-26,-6),(.80,10,-6,3)]),lambda u,v:add(v,coil=(3*S_(tau*u),),neck=(2*S_(tau*u*2),0,0))),True)
def wade(u,v,st=.17 if STAR<3 else .11,up=.15 if STAR<3 else .13):      # one long leg after the other; the head stays where it is and then darts on
    for q,p in (('L',0.),('R',.5)):
        x=(u-p)%1
        if x<.6:k=x/.6;add(v,**{'f'+q:(0,st*(.5-k)*2,0,0,0)})
        else:k=(x-.6)/.4;e=k*k*(3-2*k);add(v,**{'f'+q:(0,st*(e-.5)*2,up*S_(np.pi*k),0,(34 if STAR<3 else 5)*S_(np.pi*k))})
    w=tau*u;add(v,hips=(.022*S_(w),.012*np.cos(2*w),0),body=(3,0,2.5*S_(w)),neck=(-7*S_(2*w+.6),0,-2*S_(w)),coil=(5*S_(2*w+.4),),tail=(3*S_(2*w),0,0))
if k1:C['walk']=(1.15,[(0,{})],both(sail(1,0),wade),True)
elif k2:C['walk']=(1.05,[(0,dict(aux=(0,0,0,-.62)))],both(sail(1,0),wade,lambda u,v:flap(v,u,16,.0)),True)
else:C['walk']=(1.70,[(0,{})],both(sail(1,0),wade,lambda u,v:flap(v,u,7,.0)),True)
fy=sail(1,0)
B_=lambda **k:A(**k)
if not GIANT:
    # the stab: drawn back like a bow, then the whole neck goes
    def stab(s_):return (1.05,[(0,{}),(.27,B_(hips=(0,-.03,-.06),body=(-8,-8*s_,2*s_),neck=(-34,-8*s_,0),coil=(26,),head=(6,-6*s_,0),jaw=(3,),**L_(W(8,-6,0,.18 if k1 else .1,2,2)))),(.42,B_(hips=(0,-.09,.15),body=(26,6*s_,0),chest=(8,0,0),neck=(50,8*s_,0),coil=(-14,),head=(34,4*s_,0),jaw=(12,),tail=(-12,0,0),**L_(W(26,-24,8,.06,6,8)))),(.50,B_(hips=(0,-.09,.14),body=(25,5*s_,0),chest=(7,0,0),neck=(46,8*s_,0),coil=(-12,),head=(36,4*s_,5*s_),jaw=(0,),tail=(-10,0,0),**L_(W(20,-18,6,.1,0,0)))),(1,{})],fy,False)
    def buffet(s_):
        a,b=('wL','wR') if s_>0 else ('wR','wL')
        return (.95,[(0,{}),(.25,B_(hips=(0,.0,-.05),body=(-8,-12*s_,4*s_),chest=(-4,-8*s_,0),neck=(-8,0,0),head=(4,8*s_,0),**{a:W(48,-16,0,0,10,6),b:W(16,-6,0,.12)})),(.42,B_(hips=(0,-.05,.10),body=(14,14*s_,-4*s_),chest=(8,16*s_,0),neck=(10,0,0),head=(10,2,0),jaw=(22,),fan=(14,),**{a:W(-24,58,-14,0,-20,-24),b:W(16,-14,0,.1,6,4)})),(.56,B_(hips=(0,-.05,.08),body=(11,12*s_,-3*s_),chest=(6,12*s_,0),head=(8,2,0),jaw=(6,),**{a:W(-20,50,-10,.05,-8,-4),b:W(12,-8,0,.1)})),(1,{})],fy,False)
    C['attack']=stab(1);C['attack2']=stab(-1);C['attack3']=buffet(1 if k1 else -1)
    C['attack4']=(1.15,[(0,{}),(.20,B_(hips=(0,-.13,-.03),body=(12,0,0),neck=(-14,0,0),coil=(10,),**L_(W(36,-10,0,.1,10,8)))),(.36,dict(B_(hips=(0,.20,.0),body=(-20,0,0),neck=(-14,0,0),head=(4,0,0),jaw=(18,),fL=(0,.14,.06,0,-20),fR=(0,.06,.02,0,-10),curl=(-14,),fan=(16,),**L_(W(-22,24,-8,0,-12,-14))),hold=(0,0))),(.48,dict(B_(hips=(0,.14,.12),body=(-26,0,0),neck=(-6,0,0),head=(12,0,0),jaw=(24,),fL=(0,.34,.22,0,-46),fR=(0,.26,.14,0,-40),curl=(12,),fan=(18,),**L_(W(32,-14,0,0,12,10))),hold=(0,0))),(.64,dict(B_(hips=(0,.06,.06),fL=(0,.08,-.04,0,-8),fR=(0,.06,-.06,0,-6),**L_(W(-6,10,0,.05,-6,-6))),hold=(0,0))),(.78,B_(hips=(0,-.09,.02),body=(6,0,0),**L_(W(4,0,0,.3)))),(1,{})],fy,False)
    up,over=W(46,8,4,-.03,14,10),W(-26,52,-14,0,-18,-26)
    C['cast']=(1.75,[(0,{}),(.20,B_(hips=(0,-.12,-.03),body=(14,0,0),neck=(16,0,0),coil=(14,),head=(14,0,0),**L_(W(-6,18,-6,.40 if k1 else .2,-8,-8)))),(.46,B_(hips=(0,.0,-.04),body=(-20,0,0),chest=(-8,0,0),neck=(-16,0,0),coil=(-12,),head=(-34,8,0),jaw=(24,),fan=(24,),fL=(0,0,0,0,10),fR=(0,0,0,0,10),**L_(up))),(.565,B_(hips=(0,-.10,.08),body=(24,0,0),chest=(10,0,0),neck=(18,0,0),head=(16,0,0),jaw=(28,),fan=(26,),**L_(over))),(.70,B_(hips=(0,-.09,.07),body=(20,0,0),chest=(8,0,0),neck=(14,0,0),head=(12,0,0),jaw=(10,),fan=(16,),**L_(W(-22,48,-12,0,-14,-18)))),(1,{})],fy,False)
    hit=lambda s_:(.45 if s_>0 else .5,[(0,{}),(.27,B_(hips=(.02*s_,-.03,-.07),body=(-10,-8*s_,6*s_),neck=(-22,-10*s_,8*s_),coil=(14,),head=(-10,-14*s_,10*s_),jaw=(18,),**L_(W(18,-8,0,.30,8,10)))),(1,{})],fy,False)
    bow=B_(hips=(0,-.08,-.03),body=(24,0,0),chest=(6,0,0),neck=(30,0,0),coil=(12,),head=(38,8,0),tail=(-8,0,0),fan=(14,),**L_(W(-4,14,-6,.10,-6,-4)))
    big=lambda y:B_(hips=(0,.0,-.03),body=(-14,0,0),chest=(-6,0,0),neck=(-14,0,0),coil=(-10,),head=(-32,y,0),jaw=(26,),fan=(26,),**L_(W(44,14,4,-.03,12,10)))
    jab=lambda y:B_(hips=(0,-.02,.05),neck=(22,0,0),coil=(-8,),head=(10,y,-10),jaw=(26,),**L_(W(26,-10,0,.15,8,8)));back=B_(neck=(-12,0,0),coil=(10,),head=(-6,10,10),jaw=(4,),**L_(W(14,0,0,.45 if k1 else .1,4,4)))
    lie=dict(hips=(.10,-.80,-.02),body=(10,14,-82),chest=(4,4,-4),neck=(26,10,-6),coil=(-8,),head=(30,30,-86),jaw=(12,),tail=(4,0,0),fan=(6,),hold=(0,0),fL=(0,.14,.20,0,30),fR=(0,.02,.12,0,20),curl=(30,),wL=(24,-30,0,.60,-6,-6),wR=(-24,-40,0,.70,0,0),aux=(0,1,0,0))
    C['death']=(2.0,[(0,{}),(.13,B_(hips=(0,.0,-.08),body=(-16,-8,-8),chest=(-6,0,0),neck=(-20,0,0),head=(-24,-14,10),jaw=(30,),fan=(18,),**L_(W(36,-14,0,.1,16,14)))),(.30,B_(hips=(.05,-.20,-.04),body=(14,10,-18),neck=(16,8,-8),head=(26,10,-16),jaw=(10,),**L_(W(-2,10,0,.1,14,16)))),(.44,dict(B_(hips=(.12,-.30,-.05),body=(-4,12,-40),neck=(-8,0,0),head=(-4,16,-36),jaw=(24,),**L_(W(36,-10,0,.0,-8,-10))),hold=(.4,.4))),(.62,lie),(.68,{**lie,'hips':(.10,-.76,-.02),'body':(10,14,-78)}),(.76,lie),(1,{**lie,'head':(40,32,-92),'neck':(34,10,-6),'jaw':(6,)})],fy,False)
else:
    # nothing he does is quick except where it lands
    day,night=lambda *w:('wR',w),lambda *w:('wL',w)
    def sweep(q,o,s_):      # one wing comes down across the board: the day wing or the night wing
        n_=q=='wL';w0=-.86 if n_ else 0
        return (1.05,[(0,{}),(.26,B_(hips=(0,.0,-.04),body=(-6,-12*s_,5*s_),chest=(-3,-10*s_,0),neck=(-6,0,0),head=(-4,10*s_,0),**{q:(6 if n_ else 26,-18,0,w0,12,8),o:(6,-4,0,-.04,2,2)})),(.42,B_(hips=(0,-.05,.06),body=(12,14*s_,-5*s_),chest=(8,18*s_,0),neck=(8,4*s_,0),head=(8,2,0),jaw=(20,),fan=(12,),**{q:(-70 if n_ else -52,52,-14,w0,-22,-28),o:(10,-10,0,-.06,6,4)})),(.56,B_(hips=(0,-.05,.05),body=(10,12*s_,-4*s_),chest=(6,14*s_,0),neck=(6,3*s_,0),head=(6,2,0),jaw=(6,),**{q:(-62 if n_ else -46,48,-10,w0,-10,-8),o:(8,-6,0,-.04)})),(1,{})],fy,False)
    B0=B_
    def B_(**k):
        for q in ('wL','wR'):
            if q in k:k[q]=tuple(list(k[q])+[0]*(6-len(k[q])))
        return B0(**k)
    C['attack']=sweep('wR','wL',-1);C['attack2']=sweep('wL','wR',1)
    C['attack3']=(.95,[(0,{}),(.28,B_(hips=(0,.0,-.05),body=(-8,0,0),neck=(-20,0,0),coil=(12,),head=(-16,0,0),wL=(8,-6,0,-.1),wR=(10,-8))),(.42,B_(hips=(0,-.07,.10),body=(24,0,0),chest=(8,0,0),neck=(44,0,0),coil=(-10,),head=(40,0,0),jaw=(14,),tail=(-14,0,0),wL=(20,-20,8,-.2,8,8),wR=(20,-20,8,0,8,8))),(.52,B_(hips=(0,-.07,.10),body=(23,0,0),chest=(8,0,0),neck=(41,0,0),coil=(-8,),head=(42,0,4),wL=(16,-16,6,-.2),wR=(16,-16,6))),(1,{})],fy,False)
    C['attack4']=(1.15,[(0,{}),(.32,B_(hips=(-.07,.03,-.03),body=(-6,0,6),neck=(-6,0,0),head=(10,0,0),fL=(0,.07,.24,0,4),wL=(16,-8,0,-.2,6,6),wR=(12,-8,0,0,6,6),aux=(0,0,0,0))),(.48,B_(hips=(.05,-.07,.06),body=(12,0,-5),neck=(12,0,0),head=(24,0,0),jaw=(18,),fL=(0,.10,0,0,0),wL=(-22,14,0,-.2,-12,-14),wR=(-26,14,0,0,-12,-14),aux=(0,0,0,-.012))),(.60,B_(hips=(.03,-.04,.05),body=(8,0,-3),head=(16,0,0),fL=(0,.09,0,0,0),wL=(-10,6,0,-.1),wR=(-12,6))),(.80,B_(hips=(-.02,0,0),fL=(0,.03,.08,0,2))),(1,{})],fy,False)
    C['cast']=(1.75,[(0,{}),(.20,B_(hips=(0,-.05,-.02),body=(10,0,0),neck=(12,0,0),head=(8,0,0),wL=(-14,14,0,0,-6,-6),wR=(-20,14,0,.1,-6,-6))),(.46,B_(hips=(0,.02,-.05),body=(-14,0,0),chest=(-8,0,0),neck=(-12,0,0),head=(-38,6,0),jaw=(24,),fan=(22,),wL=(6,6,4,-.90,14,10),wR=(22,10,4,-.03,12,10))),(.565,B_(hips=(0,-.08,.07),body=(18,-10,0),chest=(10,-14,0),neck=(12,0,0),head=(14,6,0),jaw=(28,),fan=(24,),wL=(-62,64,-14,-.90,-20,-30),wR=(-20,-20,0,.16,0,0))),(.72,B_(hips=(0,-.07,.06),body=(15,-9,0),chest=(9,-12,0),neck=(10,0,0),head=(12,6,0),jaw=(10,),fan=(14,),wL=(-58,60,-12,-.58,-14,-20),wR=(-16,-16,0,.14))),(1,{})],sail(1,0,1.),False)
    hit=lambda s_:(.45 if s_>0 else .5,[(0,{}),(.28,B_(hips=(.015*s_,-.02,-.04),body=(-6,-5*s_,4*s_),neck=(-12,-6*s_,6*s_),head=(-10,-12*s_,8*s_),jaw=(16,),wL=(10,-6,0,-.1,8,8),wR=(10,-6,0,.04,8,8))),(1,{})],fy,False)
    bow=B_(hips=(0,-.05,-.02),body=(20,0,0),chest=(8,0,0),neck=(24,0,0),head=(26,8,0),fan=(12,),wL=(-34,10,0,0,-6,-4),wR=(-26,14,-6,.10,-6,-4))
    big=lambda y:B_(hips=(0,.01,-.03),body=(-12,0,0),chest=(-6,0,0),neck=(-10,0,0),head=(-34,y,0),jaw=(26,),fan=(24,),wL=(2,12,4,-.90,12,10),wR=(20,14,4,-.03,12,10))
    jab=lambda y:B_(hips=(0,-.02,.04),neck=(16,0,0),head=(8,y,-8),jaw=(24,),wL=(10,-6,0,-.14,6,6),wR=(12,-8,0,0,6,6));back=B_(neck=(-10,0,0),head=(-8,10,8),jaw=(4,),wL=(4,0,0,0),wR=(4,0,0,.06))
    lie=dict(hips=(.16,-.76,-.04),body=(8,14,-80),chest=(4,4,-4),neck=(22,10,-6),head=(30,26,-84),jaw=(12,),tail=(4,0,0),fan=(6,),hold=(0,0),fL=(0,.05,.10,0,8),fR=(0,-.02,.02,0,4),wL=(-38,-24,0,.86,-4,-4),wR=(76,0,75,.0,0,0),aux=(0,1,0,-.10))
    C['death']=(2.0,[(0,{}),(.13,B_(hips=(0,.0,-.05),body=(-10,-6,-5),neck=(-12,0,0),head=(-26,-12,8),jaw=(28,),fan=(16,),wL=(16,-8,0,-.3,14,12),wR=(18,-10,0,.05,14,12))),(.32,B_(hips=(.05,-.05,.0),body=(6,8,-12),neck=(10,8,-6),head=(18,10,-12),jaw=(10,),wL=(-8,8,0,-.2,10,12),wR=(-8,8,0,.05,12,14))),(.46,dict(B_(hips=(.14,-.24,-.02),body=(0,12,-36),neck=(-4,0,0),head=(0,16,-30),jaw=(22,),wL=(24,-10,0,-.2,-8,-10),wR=(26,-10,0,0,-8,-10)),hold=(.35,.35))),(.62,lie),(.68,{**lie,'hips':(.16,-.72,-.04),'body':(8,14,-77)}),(.76,lie),(1,{**lie,'head':(40,28,-90),'neck':(28,10,-6),'jaw':(6,),'aux':(0,1,0,-.16)})],fy,False)
C['hit']=hit(1);C['hit2']=hit(-1)
C['salute']=(2.3,[(0,{}),(.32,bow),(.62,bow),(1,{})],alive(2,.6,1,0,5,0),False)
C['display']=(2.8,[(0,{}),(.14,B_(hips=(0,-.08,0),body=(8,0,0),neck=(10,0,0),head=(8,0,0))),(.32,big(16)),(.70,big(-6)),(1,{})],alive(3,.5,2,1.,8,1.),False)
C['taunt']=(1.9,[(0,{}),(.2,back),(.38,jab(0)),(.52,back),(.68,jab(12)),(1,{})],alive(2,.5,1,0,5,0),False)
C['watch']=(3.4,[(0,{}),(1,{})],both(alive(2,1,1,1.,6,0),glance([(.0,0,0,0),(.10,-4,40,-6),(.34,-2,52,4),(.52,-4,-30,6),(.74,0,-44,-6),(.90,0,0,0)])),False)
if __name__=='__main__':run(tag,M,C,sys.argv[2].split(',') if len(sys.argv)>2 else None)
