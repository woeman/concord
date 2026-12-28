# How the Scorpion Bird-man moves: python scorp_moves.py STAR [clip,clip]
# He is a gatepost: the body gives little and the tail does the work. It hangs over him, sways, draws back and comes over his shoulder.
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from flock import *;from scorp_shape import spec,stings
STAR=int(sys.argv[1]);tag=f's{STAR}';S=spec(STAR);k1,k2,k3=[STAR==i for i in (1,2,3)];TAILS=stings(STAR)
STAND={1:dict(hips=(0,-.02,0),wL=(2,-4,0,.97,0,0),wR=(2,-4,0,.97,0,0),body=(2,0,0),head=(0,-10,0),fL=(0,.03,0,8,0),fR=(0,-.04,0,8,0)),
       2:dict(hips=(0,-.02,0),wL=(9,-8,0,.86,4,4),wR=(9,-8,0,.86,4,4),body=(0,0,0),head=(-2,-10,0),fL=(0,.04,0,8,0),fR=(0,-.05,0,8,0)),
       3:dict(hips=(0,-.02,0),wL=(44,-12,6,.02,8,4),wR=(44,-12,6,.02,8,4),body=(-2,0,0),head=(0,-10,0),fL=(.02,.03,0,10,0),fR=(.02,-.04,0,10,0),fan=(6,))}[STAR]
# the way each joint of a tail points at rest, seen from the side (0 forward, 90 up, 180 back), and the way it points when it strikes
REST=[];HITS=[]
for P,r,b,e in TAILS:
    q=[np.array(p) for p in P]+[np.array(b)];d=[q[i+1]-q[i] for i in range(len(P))];REST.append([np.degrees(np.arctan2(v[1],v[2])) for v in d]);HITS.append(list(np.interp(np.linspace(0,1,len(P)),[0,.25,.5,.75,1],[108,84,54,14,-34])))
def extra(s,v,G,X,put):
    if not k3:      # his wings are cut in one piece each: they lift off his sides and swing out from the shoulder, no more
        for q,m in (('L',1),('R',-1)):w=np.array(v['w'+q],float)-np.array(s.stand['w'+q],float);o=float(np.clip(w[0]/60+np.clip(-w[3],0,1)*.55,-.15,1.25));X[f'wing_{q}_1']=X['chest']+G['chest']@(s.J[f'wing_{q}_1']-s.J['chest']);G[f'wing_{q}_1']=G['chest']@Rt.from_rotvec([0,0,m*DEG(46*o)]).as_matrix()@Rt.from_rotvec([0,-m*DEG(.55*w[1]-14*max(o,0)),0]).as_matrix()@Rt.from_rotvec([DEG(-26*max(o,0)),0,0]).as_matrix()
    a=v['aux']      # sway (whole turns), then how far each tail has struck (0 at rest, 1 over his head and down, less than 0 drawn back)
    H=G['hips'];w=tau*float(a[0])
    for k,(P,r,b,e) in enumerate(TAILS):
        z=float(a[1+k]);n=len(P);m=1 if k==0 else -1
        for i in range(n):
            t=i/(n-1);c=(REST[k][i]-HITS[k][i])*(z if z>0 else z*.55);lag=w-1.1*t*2+k*1.9
            side=(7 if len(TAILS)<2 else 9*m)*max(z,0)*ss(t,-.2,.6)+(1.5+5*t)*S_(lag)
            n_=f'sting_{k}_{i}';put(n_,H@eu((c+(1+4.5*t)*S_(lag*1+.9),0,side)))
            if i:o=s.UP[n_];X[n_]=X[o]+G[o]@(s.J[n_]-s.J[o])*(1+{1:.26,2:.16,3:.06}[STAR]*max(z,0))      # the joints pull apart a little as it goes
M=flock(tag,S,STAND,extra=extra,flank=(80,6,4,42,.165,-.01) if STAR==3 else (94,6,4,42,.152,-.01));A=M.pose;C={}
def sway(n=2):return lambda u,v:add(v,aux=(n*u,0,0,0))
def alive(n=2,a=1.,sw=2,amp=9):
    f=[breathe(n,a),sway(sw)]
    if k3:f.append(lambda u,v:flap(v,u*n,amp,.0))
    return both(*f)
L_=lambda w,r=None:dict(wL=w,wR=r or w)
op=0 if k3 else .97
W=lambda ra,fw=0,tw=0,fo=0.,be=0,fx=0:(ra-(4 if k3 else 0),fw,tw,-op+fo if op else fo,be,fx)
Z=lambda l,r=None:dict(aux=(0,l,l if r is None else r,0))      # the tails
C['idle']=(6.,[(0,{}),(1,{})],both(alive(2),glance([(.0,0,0,0),(.16,2,22,2),(.32,-2,30,-2),(.48,3,2,1),(.62,-1,-20,-3),(.82,4,-4,2)])),True)
def tread(u,v):      # stone feet: up, over, down flat
    for q,p in (('L',0.),('R',.5)):
        x=(u-p)%1;st=.15
        if x<.6:k=x/.6;add(v,**{'f'+q:(0,st*(.5-k)*2,0,0,0)})
        else:k=(x-.6)/.4;e=k*k*(3-2*k);add(v,**{'f'+q:(0,st*(e-.5)*2,.10*S_(np.pi*k),0,16*S_(np.pi*k))})
    w=tau*u;add(v,hips=(.028*S_(w),.014*np.cos(2*w+2.4)-.014,0),body=(5+1.2*S_(2*w),4*S_(w),4*S_(w)),chest=(0,-5*S_(w),-2.5*S_(w)),head=(-3,0,-1.5*S_(w)),tail=(3*S_(2*w),-4*S_(w),0))
C['walk']=(1.0 if STAR<3 else 1.1,[(0,{})],both(sway(1),tread,*( [lambda u,v:flap(v,u,8,.0)] if k3 else [])),True)
fy=sway(1)
def strike(s_):      # drawn back over the hips, then over the shoulder and down
    back,go,hold_=(Z(-1.),Z(1.),Z(.88)) if not k3 else ((Z(-1.,-.2),Z(1.,-.1),Z(.88,0)) if s_>0 else (Z(-.2,-1.),Z(-.1,1.),Z(0,.88)))
    return (1.05,[(0,{}),(.27,A(hips=(0,-.02,-.07),body=(-12,-10*s_,3*s_),chest=(-6,-8*s_,0),head=(8,8*s_,0),fan=(8,),**back,**L_(W(14,-6,0,.70 if op else 0,4,4)))),(.42,A(hips=(0,-.07,.13),body=(24,10*s_,-3*s_),chest=(10,10*s_,0),head=(-12,-6*s_,0),tail=(16,0,0),fan=(14,),**go,**L_(W(30,-22,6,.45 if op else 0,8,10)))),(.53,A(hips=(0,-.07,.12),body=(22,9*s_,-3*s_),chest=(8,8*s_,0),head=(-10,-5*s_,0),tail=(12,0,0),fan=(10,),**hold_,**L_(W(22,-16,4,.55 if op else 0,0,0)))),(1,{})],fy,False)
C['attack']=strike(1);C['attack2']=strike(-1)
def buffet(s_):      # a wing of stone, swung flat
    a,b=('wL','wR') if s_>0 else ('wR','wL')
    return (1.0,[(0,{}),(.26,A(hips=(0,.0,-.06),body=(-8,-16*s_,5*s_),chest=(-4,-14*s_,0),head=(2,14*s_,0),**Z(-.3),**{a:W(46,-20,0,0,10,6),b:W(16,-6,0,.55 if op else 0)})),(.40,A(hips=(0,-.05,.11),body=(14,18*s_,-5*s_),chest=(8,20*s_,0),head=(2,-10*s_,0),fan=(12,),**Z(.15),**{a:W(-20,60,-14,0,-18,-22),b:W(18,-14,0,.4 if op else 0,6,4)})),(.54,A(hips=(0,-.05,.09),body=(12,16*s_,-4*s_),chest=(6,16*s_,0),head=(2,-8*s_,0),**Z(.05),**{a:W(-18,54,-10,.03,-8,-4),b:W(14,-8,0,.5 if op else 0)})),(1,{})],fy,False)
C['attack3']=buffet(-1)
C['attack4']=(1.15,[(0,{}),(.22,A(hips=(0,-.13,-.05),body=(12,0,0),head=(-4,0,0),**Z(-.6),**L_(W(34,-10,0,.1 if op else 0,10,8)))),(.38,dict(A(hips=(0,.22,.04),body=(-16,0,0),head=(4,0,0),fL=(.0,.18,.06,0,-30),fR=(.0,.12,.02,0,-26),curl=(-20,),fan=(16,),**Z(-1.),**L_(W(-20,22,-8,0,-12,-14))),hold=(0,0))),(.50,dict(A(hips=(0,.10,.16),body=(-10,0,0),head=(8,0,0),fL=(.0,.26,.06,0,-40),fR=(.0,.20,.02,0,-36),curl=(14,),fan=(18,),**Z(.2),**L_(W(30,-14,0,0,12,10))),hold=(0,0))),(.58,A(hips=(0,-.12,.10),body=(16,0,0),head=(-6,0,0),fL=(0,.12,0,0,0),fR=(0,.10,0,0,0),**Z(.7),**L_(W(10,-6,0,.2 if op else 0)))),(.74,A(hips=(0,-.08,.05),body=(8,0,0),fL=(0,.06,.03,0,0),fR=(0,.05,0,0,0),**Z(.2))),(1,{})],fy,False)
# Gate Sting: he sets his feet, opens, and the sting goes into the ground in front of them like a key into a lock
C['cast']=(1.75,[(0,{}),(.20,A(hips=(0,-.10,-.03),body=(12,0,0),head=(10,0,0),**Z(-.3),**L_(W(6,14,-6,.5 if op else .1,-8,-8)))),(.46,A(hips=(0,.01,-.07),body=(-16,0,0),chest=(-8,0,0),head=(-12,6,0),fan=(20,),**Z(-1.25),**L_(W(48,8,4,0,14,10)))),(.565,A(hips=(0,-.12,.13),body=(32,0,0),chest=(14,0,0),head=(-14,0,0),tail=(20,0,0),fan=(24,),**Z(1.08),**L_(W(-22,34,-12,0,-22,-26)))),(.72,A(hips=(0,-.11,.12),body=(30,0,0),chest=(12,0,0),head=(-12,0,0),tail=(16,0,0),fan=(16,),**Z(1.02),**L_(W(-16,28,-8,.05,-8,-6)))),(1,{})],sway(1),False)
hit=lambda s_:(.45 if s_>0 else .5,[(0,{}),(.27,A(hips=(.02*s_,-.02,-.06),body=(-8,-8*s_,6*s_),chest=(-4,-6*s_,3*s_),head=(-8,-12*s_,6*s_),**Z(-.4),**L_(W(14,-8,0,.6 if op else -.02,8,10)))),(1,{})],fy,False)
C['hit']=hit(1);C['hit2']=hit(-1)
bow=A(hips=(0,-.05,-.03),body=(20,0,0),chest=(8,0,0),head=(16,8,0),tail=(-4,0,0),fan=(12,),**Z(.12),**L_(W(6,12,-4,.55 if op else .1,-4,-4)))
C['salute']=(2.3,[(0,{}),(.32,bow),(.62,bow),(1,{})],alive(2,.6,1,7),False)
big=lambda y:A(hips=(0,.0,-.04),body=(-12,0,0),chest=(-6,0,0),head=(-8,y,0),fan=(24,),**Z(-1.1),**L_(W(48,12,4,0,12,10)))
C['display']=(2.8,[(0,{}),(.14,A(hips=(0,-.08,0),body=(8,0,0),head=(6,0,0),**Z(.1),**L_(W(10,10,0,.6 if op else .06,-6,-6)))),(.32,big(14)),(.70,big(-8)),(1,{})],alive(3,.5,2,9),False)
jab=lambda y:A(hips=(0,-.03,.05),body=(10,y,0),head=(-4,-y,-5),**Z(.62),**L_(W(20,-10,0,.6 if op else 0,8,8)));back=A(body=(-5,0,0),head=(2,8,6),**Z(-.6),**L_(W(12,0,0,.75 if op else 0,4,4)))
C['taunt']=(1.9,[(0,{}),(.2,back),(.36,jab(6)),(.50,back),(.66,jab(-6)),(1,{})],alive(2,.5,1,6),False)
C['watch']=(3.4,[(0,{}),(1,{})],both(alive(2,1,1,8),glance([(.0,0,0,0),(.10,-3,34,-3),(.34,-2,44,2),(.52,-3,-26,3),(.74,0,-38,-3),(.90,0,0,0)])),False)
lie=dict(hips=(.10,-.50,-.06),body=(8,12,-80),chest=(2,4,-4),neck=(4,8,-4),head=(4,20,-84),tail=(4,0,0),fan=(6,),hold=(0,0),fL=(0,.10,.10,0,20),fR=(0,.02,.06,0,14),curl=(30,),wL=(24,-26,0,.80,-6,-6),wR=(-10,-20,0,.90,0,0),aux=(0,-.5,-.35,0))
if k3:lie.update(wL=(16,-20,0,.74,-4,-4),wR=(70,-10,70,.10,0,0))
C['death']=(2.0,[(0,{}),(.13,A(hips=(0,.0,-.08),body=(-12,-8,-6),chest=(-6,0,0),head=(-12,-12,8),fan=(16,),**Z(-1.),**L_(W(34,-14,0,.1,14,12)))),(.30,A(hips=(.05,-.10,-.02),body=(10,8,-14),head=(12,8,-12),**Z(.35),**L_(W(6,8,0,.2,12,14)))),(.44,dict(A(hips=(.12,-.16,-.04),body=(-2,12,-38),head=(-4,14,-34),**Z(-.4),**L_(W(26,-10,0,.2,-6,-8))),hold=(.4,.4))),(.62,lie),(.68,{**lie,'hips':(.10,-.46,-.06),'body':(8,12,-76)}),(.76,lie),(1,{**lie,'head':(8,24,-88),'aux':(0,-.75,-.6,0)})],sway(1),False)
if __name__=='__main__':run(tag,M,C,sys.argv[2].split(',') if len(sys.argv)>2 else None)
