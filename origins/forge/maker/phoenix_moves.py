# How the phoenix moves: python phoenix_moves.py STAR [clip,clip]
# One star: he rides the egg, and when he walks it rolls under him. Two: on his nest, wings drooping, embers going round. Three: he hangs in the air and the tail streams.
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from flock import *;from phoenix_shape import spec,STREAMS
STAR=int(sys.argv[1]);tag=f'f{STAR}';S=spec(STAR);k1,k2,AIR=[STAR==i for i in (1,2,3)]
STAND={1:dict(hips=(0,.345,-.03),wL=(2,-4,0,.97,0,0),wR=(2,-4,0,.97,0,0),body=(4,0,0),head=(2,-14,0),fL=(-.045,.0,.340,4,0),fR=(-.045,.0,.340,4,0),curl=(16,)),
       2:dict(hips=(0,.155,0),wL=(30,-22,8,.24,-6,-4),wR=(30,-22,8,.24,-6,-4),body=(6,0,0),head=(2,-16,0),fL=(.01,.02,.150,12,0),fR=(.01,-.03,.150,12,0),curl=(14,),fan=(4,)),
       3:dict(hips=(0,.42,0),wL=(46,-14,8,.04,8,4),wR=(46,-14,8,.04,8,4),body=(-20,0,0),chest=(6,0,0),head=(4,-14,0),hold=(0,0),fL=(-.01,.05,.07,0,-24),fR=(-.01,.09,.10,0,-28),curl=(34,),tail=(0,0,0))}[STAR]
def extra(s,v,G,X,put):
    a=v['aux']      # fire: how far the flames have run (whole turns), roll: how far the egg has rolled (turns), how much the fire flares, how far the nest or egg is carried
    w=tau*float(a[0]);fl=1+float(a[2])
    if k1:
        q=eu((360*float(a[1]),0,0));X['egg']=s.J['egg']+np.array([0,float(a[3]),0]);G['egg']=q
    if k2:X['nest']=s.J['nest']+np.array([0,float(a[3]),0]);G['nest']=eu((0,0,0))
    if STAR>1:
        put('crest_1',G['head']@eu((-6+7*S_(w)-16*float(a[2]),0,6*S_(w+1))));put('crest_2',G['crest_1']@eu((-4+12*S_(w-1.),0,9*S_(w))))
        for i in (1,2):q=eu((5*S_(w+i),(1 if i<2 else -1)*360*float(a[1]),4));G[f'spark_{i}']=q;X[f'spark_{i}']=np.array([0,s.J['spark_1'][1]+np.array(v['hips'])[1]*.6+.07*S_(w+i*2),0.])
    if AIR:
        for i,(ang,L,wd,ph) in enumerate(STREAMS):
            R=G['tail_1']
            for j in range(4):
                lag=w-j*1.05+ph*1.7;A=(4,8,12,16)[j]*(.8+.3*float(a[2]));R=R@eu((A*.75*S_(lag)-6*float(a[2]),A*.45*S_(lag*1+1.3),A*S_(lag+.6)));put(f'fire_{i}_{j+1}',R)
M=flock(tag,S,STAND,extra=extra,**(dict(flank=(82,4,4,42,.135,-.01)) if k1 else {}));A=M.pose;C={}
def burn(n,turns=0.,roll=0.):return lambda u,v:add(v,aux=(n*u,(turns if STAR>1 else roll)*u,0,0))
def alive(n=2,a=1.,fire=4,turns=1.,amp=15,beats=0):
    f=[breathe(n,a),burn(fire,turns)]
    if AIR:f.append(lambda u,v:flap(v,u*(beats or n),amp,.035))
    if k1:f.append(lambda u,v:add(v,aux=(0,.012*S_(tau*u*n),0,0),body=(0,0,1.2*S_(tau*u*n))))
    return both(*f)
L_=lambda w,r=None:dict(wL=w,wR=r or w)
op=.97 if k1 else .26 if k2 else 0      # how folded his wings are at rest: a stroke opens them first
W=lambda ra,fw=0,tw=0,fo=0.,be=0,fx=0:(ra,fw,tw,-op+fo if op else fo,be,fx)      # an opened wing
C['idle']=(6.,[(0,{}),(1,{})],both(alive(2,1,6,1.,15,5),glance([(.0,0,0,0),(.13,3,26,5),(.27,-3,38,-4),(.44,4,2,3),(.60,-2,-26,-6),(.80,8,-6,3)]),(lambda u,v:add(v,**L_((6*ss(u,.62,.68)*(1-ss(u,.74,.82)),0,0,-.16*ss(u,.62,.68)*(1-ss(u,.74,.82)),0,0)))) if STAR<3 else (lambda u,v:None)),True)
if k1:      # the egg rolls and he treads it backwards
    def tread(u,v):
        for q,p in (('L',0.),('R',.5)):
            x=(u-p)%1;st=.10
            if x<.55:k=x/.55;z=st*(.5-k)*2;add(v,**{'f'+q:(0,z,-.5*z*z/.17,0,0)})
            else:k=(x-.55)/.45;e=k*k*(3-2*k);z=st*(e-.5)*2;add(v,**{'f'+q:(0,z,-.5*z*z/.17+.09*S_(np.pi*k),0,10*S_(np.pi*k))})
        w=tau*u;add(v,aux=(0,-u*0+.0,0,0),hips=(.02*S_(w),.010*np.cos(2*w),0),body=(4,0,4*S_(w)),head=(-3,0,-3*S_(w)),wL=(8+7*S_(w),0,0,-.22-.06*S_(w),0,0),wR=(8-7*S_(w),0,0,-.22+.06*S_(w),0,0),tail=(5*S_(2*w),0,0));v['aux'][1]+=u
    C['walk']=(.92,[(0,{})],tread,True)
elif k2:C['walk']=(.80,[(0,dict(A(hips=(0,.10,0),body=(12,0,0),head=(-6,0,0),fL=(0,0,.10,0,0),fR=(0,0,.10,0,0),aux=(0,0,.4,.10)))),],both(burn(1,0),lambda u,v:(flap(v,u,38,.05),add(v,wL=(14,6,0,-.30,0,0),wR=(14,6,0,-.30,0,0),aux=(0,0,0,-.035*np.cos(tau*u-.7)),fL=(0,0,-.035*np.cos(tau*u-.7),0,0),fR=(0,0,-.035*np.cos(tau*u-.7),0,0)))),True)
else:C['walk']=(.84,[(0,A(body=(24,0,0),head=(-4,0,0),tail=(-14,0,0),aux=(0,0,.3,0)))],both(burn(2,0),lambda u,v:flap(v,u,34,.05)),True)
fy=burn(3,0)
def buffet(s_):
    a,b=('wL','wR') if s_>0 else ('wR','wL')
    return (1.05,[(0,{}),(.24,A(hips=(0,.03,-.05),body=(-9,-14*s_,4*s_),chest=(-4,-10*s_,0),head=(2,10*s_,0),jaw=(6,),**{a:W(48 if STAR<3 else 32,-16,0,0,10,6),b:W(12,-6,0,.12)})),(.42,A(hips=(0,-.03,.09),body=(15,15*s_,-4*s_),chest=(8,16*s_,0),head=(8,2,0),jaw=(22,),fan=(12,),aux=(0,0,.8,0),**{a:W(-24 if STAR<3 else -40,58,-14,0,-20,-24),b:W(14,-14,0,.1,6,4)})),(.56,A(hips=(0,-.03,.08),body=(12,13*s_,-3*s_),chest=(6,13*s_,0),head=(6,2,0),jaw=(8,),**{a:W(-22 if STAR<3 else -36,52,-10,.05,-8,-4),b:W(12,-8,0,.1)})),(1,{})],fy,False)
C['attack']=buffet(1);C['attack2']=buffet(-1)
C['attack3']=(.95,[(0,{}),(.28,A(hips=(0,.02,-.07),body=(-12,0,0),neck=(-22,0,0),head=(-10,0,0),jaw=(8,),**L_(W(20,-14,0,.3,6,4)))),(.42,A(hips=(0,-.05,.11),body=(24,0,0),neck=(28,0,0),head=(22,0,0),jaw=(30,),fan=(14,),aux=(0,0,.8,0),**L_(W(34,-30,10,.05,10,10)))),(.50,A(hips=(0,-.05,.10),body=(23,0,0),neck=(26,0,0),head=(26,0,0),jaw=(-2,),**L_(W(28,-26,8,.1,-4,-6)))),(1,{})],fy,False)
free=dict(hold=(0,0))
C['attack4']=(1.15,[(0,{}),(.20,A(hips=(0,-.08,-.04),body=(10,0,0),head=(4,0,0),**L_(W(34,-10,0,.1,10,8)))),(.36,dict(A(hips=(0,.26,.02),body=(-22,0,0),head=(-2,0,0),jaw=(18,),fL=(.0,.20,.02,0,-40),fR=(.0,.14,.0,0,-36),curl=(-24,),fan=(16,),aux=(0,0,.8,0),**L_(W(-22,24,-8,0,-12,-14))),**free)),(.48,dict(A(hips=(0,.17,.17),body=(-15,0,0),head=(6,0,0),jaw=(24,),fL=(.0,.32,-.02,0,-54),fR=(.0,.26,-.04,0,-50),curl=(10,),fan=(18,),aux=(0,0,1.,0),**L_(W(30,-14,0,0,12,10))),**free)),(.64,dict(A(hips=(0,.08,.08),fL=(0,.1,-.1,0,-16),fR=(0,.08,-.1,0,-16),**L_(W(-6,10,0,.05,-6,-6))),**free)),(.78,A(hips=(0,-.05,.02),body=(6,0,0),**L_(W(0,0,0,.5 if op else 0)))),(1,{})],fy,False)
# Egg of Myrrh: he rises, burning, and throws himself open
C['cast']=(1.75,[(0,{}),(.20,A(hips=(0,-.09,-.03),body=(14,0,0),neck=(10,0,0),head=(18,0,0),aux=(0,0,.4,0),**L_(W(-14,18,-6,.45 if op else .28,-8,-8)))),(.46,dict(A(hips=(0,.30,-.05),body=(-18,0,0),chest=(-8,0,0),neck=(-14,0,0),head=(-30,8,0),jaw=(28,),fan=(24,),aux=(0,0,1.4,0),fL=(0,.04,-.25 if STAR<3 else 0,0,-20),fR=(0,.0,-.25 if STAR<3 else 0,0,-20),curl=(20,),**L_(W(40 if op else 22,12,4,-.03,14,10))),**free)),(.565,A(hips=(0,-.08,.06),body=(20,0,0),chest=(8,0,0),neck=(12,0,0),head=(14,0,0),jaw=(32,),fan=(26,),aux=(0,0,1.6,0),**L_(W(-30 if op else -46,30,-12,0,-22,-26)))),(.68,A(hips=(0,-.07,.05),body=(16,0,0),chest=(6,0,0),head=(10,0,0),jaw=(16,),fan=(16,),aux=(0,0,.8,0),**L_(W(-24 if op else -40,26,-8,.02,-6,-4)))),(1,{})],burn(4,1.),False)
C['hit']=(.45,[(0,{}),(.26,A(hips=(.02,-.01,-.06),body=(-9,-8,6),chest=(-4,-6,4),head=(-12,-16,8),jaw=(16,),**L_(W(16,-8,0,.45 if op else -.05,8,10)))),(1,{})],burn(2,0),False)
C['hit2']=(.5,[(0,{}),(.28,A(hips=(-.02,-.05,-.02),body=(10,8,-7),head=(18,14,-10),jaw=(10,),**L_(W(6 if op else -12,8,0,.5 if op else .06,-6,-8)))),(1,{})],burn(2,0),False)
bow=A(hips=(0,-.05,-.03),body=(24,0,0),chest=(6,0,0),neck=(8,0,0),head=(32,10,0),tail=(-8,0,0),fan=(14,),**L_(W(-4 if op else -20,14,-6,.10,-6,-4)))
C['salute']=(2.3,[(0,{}),(.32,bow),(.62,bow),(1,{})],alive(2,.6,3,0,14,3),False)
big=lambda y:A(hips=(0,.05,-.03),body=(-12,0,0),chest=(-6,0,0),neck=(-10,0,0),head=(-20,y,0),jaw=(28,),fan=(26,),aux=(0,0,1.2,0),**L_(W(42 if op else 22,14,4,-.03,12,10)))
C['display']=(2.8,[(0,{}),(.14,A(hips=(0,-.07,0),body=(8,0,0),head=(8,0,0),**L_(W(-6 if op else -24,12,0,.4 if op else .2,-6,-6)))),(.32,big(16)),(.70,big(-6)),(1,{})],both(alive(3,.5,6,1.,14,4),lambda u,v:add(v,**L_((5*S_(u*60)*ss(u,.3,.4)*(1-ss(u,.62,.72)),0,0,0,5*S_(u*60-.6)*ss(u,.3,.4)*(1-ss(u,.62,.72)),0)))),False)
C['taunt']=(1.9,[(0,{}),(.2,A(neck=(-8,0,0),head=(-10,18,16),**L_(W(12,0,0,.55 if op else 0,4,4)))),(.38,A(hips=(0,-.02,.05),neck=(14,0,0),head=(10,0,-12),jaw=(28,),aux=(0,0,.8,0),**L_(W(26,-10,0,.15 if op else 0,8,8)))),(.52,A(neck=(-4,0,0),head=(-8,0,10),jaw=(6,),**L_(W(18,-6,0,.3 if op else 0,4,4)))),(.68,A(hips=(0,-.02,.05),neck=(14,0,0),head=(10,10,-10),jaw=(28,),aux=(0,0,.8,0),**L_(W(26,-10,0,.15 if op else 0,8,8)))),(1,{})],alive(2,.5,3,0,14,3),False)
C['watch']=(3.4,[(0,{}),(1,{})],both(alive(2,1,4,0,15,3),glance([(.0,0,0,0),(.10,-4,40,-6),(.34,-2,52,4),(.52,-4,-30,6),(.74,0,-44,-6),(.90,0,0,0)])),False)
y0=STAND['hips'][1];gy=.0 if k1 else .10 if k2 else 0      # what he comes down on: the floor, or his own nest
f0=STAND['fL'][2]
lie=dict(hips=(.10,-.50+gy,-.06),body=(10,14,-80),chest=(4,4,-6),neck=(8,10,-6),head=(16,30,-86),jaw=(12,),tail=(4,0,0),fan=(6,),hold=(0,0),fL=(0,.10,.16,0,30),fR=(0,.04,.10,0,20),curl=(46,),wL=(20,-30,0,.62,-6,-6),wR=(-24,-40,0,.70,0,0),aux=(0,.0,-.8,0))
if k1:lie={**lie,'hips':(.16,-.50,.48)}      # he slides off the egg
C['death']=(2.0,[(0,{}),(.13,A(hips=(0,.04,-.10),body=(-16,-8,-8),chest=(-6,0,0),head=(-24,-14,10),jaw=(30,),fan=(18,),aux=(0,0,1.4,0),**L_(W(34,-14,0,.1,16,14)))),(.30,A(hips=(.04,-.12 if not AIR else -.45,-.04),body=(12,10,-18),head=(20,10,-16),jaw=(10,),**L_(W(-6,10,0,.1,14,16)))),(.42,dict(A(hips=(.10 if not k1 else .22,-.02 if not AIR else -.40,-.05),body=(-6,12,-28),head=(-8,16,-24),jaw=(24,),aux=(0,0,1.,0),**L_(W(34,-10,0,.0,-8,-10))),**free)),(.62,lie),(.68,{**lie,'hips':tuple(np.array(lie['hips'])+[0,.04,0]),'body':(10,14,-76)}),(.76,lie),(1,{**lie,'head':(20,32,-92),'jaw':(6,),'curl':(60,)})],burn(4,0),False)
if __name__=='__main__':run(tag,M,C,sys.argv[2].split(',') if len(sys.argv)>2 else None)
