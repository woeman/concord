# How the Eagle of Baalshamin moves: python eagle_moves.py STAR [clip,clip]
# One star: a carving with one wing; he leads with it and with his beak. Two: hung in the air on a slow beat, the bolt in his claws. Three: he stands, and the sky moves.
import sys,os,copy;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from flock import *;import bird as bd
STAR=int(sys.argv[1]);tag=f'g{STAR}';S=copy.deepcopy(bd.EAGLE);S['wing']['scale']={1:.80,2:1.06,3:1.30}[STAR]
if STAR==3:S['wing'].update(arm=.54,w=.128,L=(.64,.76,.79,.76,.70,.63,.57,.52,.49))
AIR=STAR==2
STAND={1:dict(wL=(32,-22,4,.30,2,2),wR=(8,-10,0,0,0,0),head=(-12,-16,0),body=(17,0,0),tail=(6,0,0),fL=(0,.03,0,8,0),fR=(0,-.03,0,8,0),neck=(2,-6,0)),
       2:dict(hips=(0,.36,0),wL=(46,-22,8,.05,8,4),wR=(46,-22,8,.05,8,4),body=(20,0,0),chest=(-8,0,0),head=(2,-10,0),neck=(4,0,0),tail=(4,0,0),fan=(6,),hold=(0,0),fL=(-.01,.07,.06,0,0),fR=(-.01,.07,.06,0,0),curl=(42,)),
       3:dict(wL=(56,-20,6,.03,8,4),wR=(56,-20,6,.03,8,4),head=(-13,-12,0),body=(16,0,0),tail=(4,0,0),fL=(0,.02,0,10,0),fR=(0,-.02,0,10,0),fan=(4,))}[STAR]
def extra(s,v,G,X,put):
    a=v['aux']      # sky turned (whole turns), wings of the small eagles, how wide the sky stands
    if STAR==2:
        T=(X['leg_L_4']+X['leg_R_4'])/2;R=G['hips'];lr=X['leg_L_4']-X['leg_R_4'];fw=G['chest']@np.array([0,0,1.]);lr=n_(n_(lr*[1,.25,1]+n_(np.cross([0,1.,0],fw))*.04)*(1-float(a[3]))+np.array([.45,.10,.9])*float(a[3]));z=n_(np.cross(lr,[0,1,0]));Q=np.stack([lr,np.cross(z,lr),z],1)@Rt.from_rotvec([0,0,DEG(12)+float(a[0])*.5]).as_matrix();G['bolt']=Q;X['bolt']=T+Q@(s.J['bolt']-(s.J['leg_L_4']+s.J['leg_R_4'])/2);X['bolt'][1]=max(X['bolt'][1],s.J['bolt'][1]-.02)
    if STAR==3:
        k=1+float(a[2]);X['sky']=s.J['sky']+np.array(v['hips'])*.6+[0,.0,0];G['sky']=np.eye(3)
        for i in range(4):q=eu((7*S_(i*2.1),360*float(a[0])*(1,2,1,-1)[i],6*np.cos(i*1.7)));G[f'orb_{i+1}']=q;X[f'orb_{i+1}']=X['sky']+(k-1)*(q@n_(np.array([0,.3,0])))*.3
        for i in range(3):
            t=float(a[0])*(1,1,2)[i];q=eu((6*S_(i*2+1),-360*t,5));n=f'kite_{i+1}';G[n]=q;X[n]=X['sky'].copy();b=f'kbody_{i+1}';put(b,q@eu((0,0,0)));an=i*2.0944;ax=np.array([-np.sin(an),0,np.cos(an)]);f=DEG(12+26*S_(tau*(float(a[1])+i*.3)))
            for w,m in (('L',1),('R',-1)):put(f'kwing_{i+1}{w}',q@Rt.from_rotvec(-ax*f*m*-1).as_matrix())
M=flock(tag,S,STAND,extra=extra);A=M.pose;C={}
turn=lambda n=1.,b=4:(lambda u,v:add(v,aux=(n*u,b*u,0,0))) if STAR==3 else (lambda u,v:None)
crackle=lambda n:(lambda u,v:add(v,aux=(.16*S_(tau*u*n)+.05*S_(tau*u*n*3),0,0,0))) if STAR==2 else (lambda u,v:None)
def alive(n=2,a=1.,beats=0,amp=17,T=0,b=4):
    f=[breathe(n,a),turn(T,b),crackle(n)]
    if AIR:f.append(lambda u,v:flap(v,u*(beats or n),amp,.030))
    return both(*f)
k1=STAR==1
L_=lambda w,r=None:dict(wL=w,wR=(tuple(np.array(w)*[.5,.4,.3,0,0,0]) if k1 else r or w))      # both wings alike; the stump only lifts a little
C['idle']=(6.,[(0,{}),(1,{})],both(alive(2 if k1 else 3,1,6 if AIR else 0,17,1.,12),glance([(.0,0,0,0),(.16,2,28,4),(.30,-4,34,-3),(.46,3,6,2),(.62,-2,-20,-5),(.80,4,-8,3)])),True)
if AIR:C['walk']=(.84,[(0,dict(body=(30,0,0),head=(10,0,0),tail=(-12,0,0),neck=(-2,0,0)))],both(crackle(2),lambda u,v:flap(v,u,34,.05)),True)
else:C['walk']=(.86 if k1 else 1.0,[(0,A(**L_((-8,0,0,.10,0,0))))],both(stride(.36,.14),turn(0 if k1 else 1.,2)),True)
# strikes: the open wing brought down like a door; then the other; the beak; both feet
def buffet(s_):
    a,b=('wL','wR') if s_>0 or k1 else ('wR','wL');z=.16
    return (1.05,[(0,{}),(.24,A(hips=(0,.02,-.07),body=(-10,-14*s_,4*s_),chest=(-4,-10*s_,0),head=(2,10*s_,0),jaw=(6,),**{a:(34,-26,0,-.4,10,6),b:(8,-8,0,0,0,0)})),(.42,A(hips=(0,-.05,.13),body=(16,16*s_,-4*s_),chest=(8,16*s_,0),head=(10,2,0),jaw=(20,),fan=(10,),**{a:(-40,58,-14,-.45,-20,-24),b:(12,-14,0,0,6,4)})),(.56,A(hips=(0,-.05,.11),body=(13,14*s_,-3*s_),chest=(6,13*s_,0),head=(8,2,0),jaw=(8,),**{a:(-36,52,-10,-.4,-8,-4),b:(8,-8,0,0,0,0)})),(1,{})],both(crackle(3),turn(0,3)),False)
C['attack']=buffet(1);C['attack2']=buffet(-1)
C['attack3']=(.95,[(0,{}),(.28,A(hips=(0,.02,-.10),body=(-12,0,0),neck=(-22,0,0),head=(-10,0,0),jaw=(8,),**L_((14,-14,0,0,6,4)))),(.42,A(hips=(0,-.06,.17),body=(26,0,0),neck=(26,0,0),head=(22,0,0),jaw=(26,),fan=(14,),**L_((20,-30,10,.05,10,10)))),(.50,A(hips=(0,-.06,.16),body=(25,0,0),neck=(24,0,0),head=(26,0,0),jaw=(-2,),**L_((16,-26,8,.05,-4,-6)))),(1,{})],both(crackle(3),turn(0,3)),False)
G0=dict(hold=(0,0)) if not AIR else {}
C['attack4']=(1.15,[(0,{}),(.20,A(hips=(0,-.13,-.05),body=(10,0,0),head=(4,0,0),**L_((22,-10,0,-.1,10,8)))),(.36,dict(A(hips=(0,.30,.02),body=(-24,0,0),head=(-2,0,0),jaw=(18,),fL=(.0,.20,.24,0,-40),fR=(.0,.14,.20,0,-36),curl=(-24,),fan=(16,),**L_((-34,24,-8,-.2,-12,-14))),**G0)),(.48,dict(A(hips=(0,.20,.20),body=(-16,0,0),head=(6,0,0),jaw=(24,),fL=(.0,.32,.20,0,-54),fR=(.0,.26,.16,0,-50),curl=(20 if not AIR else 0,),fan=(18,),**L_((20,-14,0,-.1,12,10))),**G0)),(.64,dict(A(hips=(0,.10,.10),body=(-4,0,0),fL=(0,.1,.1,0,-16),fR=(0,.08,.08,0,-16),**L_((-14,10,0,-.1,-6,-6))),**G0)),(.78,A(hips=(0,-.09,.02),body=(6,0,0),hold=(0,0))),(1,{})],both(crackle(3),turn(0,3)),False)
# Lord of the Skies: he opens everything he has, looks up, and calls it down
C['cast']=(1.75,[(0,{}),(.20,A(hips=(0,-.13,-.03),body=(14,0,0),neck=(8,0,0),head=(16,0,0),**L_((-30,18,-6,.28,-8,-8)))),(.46,A(hips=(0,.05 if not AIR else .16,-.05),body=(-16,0,0),chest=(-8,0,0),neck=(-14,0,0),head=(-34,8,0),jaw=(26,),fan=(20,),aux=(.5 if STAR==2 else 0,0,.5,0),**L_((26,12,4,-.6 if k1 else -.05,14,10)))),(.565,A(hips=(0,-.12,.08),body=(20,0,0),chest=(8,0,0),neck=(10,0,0),head=(14,0,0),jaw=(30,),fan=(24,),**L_((-46,30,-12,-.4 if k1 else 0,-22,-26)))),(.68,A(hips=(0,-.10,.07),body=(16,0,0),chest=(6,0,0),head=(10,0,0),jaw=(16,),fan=(16,),**L_((-40,26,-8,-.3 if k1 else 0,-6,-4)))),(1,{})],both(turn(1.,5),crackle(6)),False)
C['hit']=(.45,[(0,{}),(.26,A(hips=(.02,-.02,-.08),body=(-9,-8,6),chest=(-4,-6,4),head=(-12,-16,8),jaw=(16,),**L_((16,-8,0,-.05,8,10)))),(1,{})],turn(0,2),False)
C['hit2']=(.5,[(0,{}),(.28,A(hips=(-.02,-.07,-.03),body=(10,8,-7),head=(18,14,-10),jaw=(10,),**L_((-12,8,0,.06,-6,-8)))),(1,{})],turn(0,2),False)
C['salute']=(2.3,[(0,{}),(.32,A(hips=(0,-.07,-.03),body=(26,0,0),chest=(6,0,0),neck=(8,0,0),head=(32,14 if k1 else 10,0),tail=(-10,0,0),fan=(12,),**L_((-20,14,-6,.0,-6,-4)))),(.62,A(hips=(0,-.07,-.03),body=(26,0,0),chest=(6,0,0),neck=(8,0,0),head=(33,14 if k1 else 10,0),tail=(-10,0,0),fan=(12,),**L_((-20,14,-6,.0,-6,-4)))),(1,{})],alive(2,.6,3,14,0,4),False)
C['display']=(2.8,[(0,{}),(.14,A(hips=(0,-.10,0),body=(8,0,0),head=(8,0,0),**L_((-24,12,0,.2,-6,-6)))),(.32,A(hips=(0,.04,-.03),body=(-12,0,0),chest=(-6,0,0),neck=(-10,0,0),head=(-20,16,0),jaw=(28,),fan=(22,),**L_((24,14,4,-.55 if k1 else -.05,12,10)))),(.70,A(hips=(0,.04,-.03),body=(-12,0,0),chest=(-6,0,0),neck=(-10,0,0),head=(-20,-6,0),jaw=(26,),fan=(22,),**L_((22,14,4,-.55 if k1 else -.05,10,8)))),(1,{})],both(alive(3,.5,4,14,1.,6),lambda u,v:add(v,**L_((5*S_(u*60)*ss(u,.3,.4)*(1-ss(u,.62,.72)),0,0,0,5*S_(u*60-.6)*ss(u,.3,.4)*(1-ss(u,.62,.72)),0)))),False)
C['taunt']=(1.9,[(0,{}),(.2,A(neck=(-8,0,0),head=(-10,18,16),**L_((8,0,0,0,4,4)))),(.38,A(hips=(0,-.03,.06),neck=(14,0,0),head=(10,0,-12),jaw=(28,),**L_((18,-10,0,-.12,8,8)))),(.52,A(neck=(-4,0,0),head=(-8,0,10),jaw=(6,),**L_((12,-6,0,-.05,4,4)))),(.68,A(hips=(0,-.03,.06),neck=(14,0,0),head=(10,10,-10),jaw=(28,),**L_((18,-10,0,-.12,8,8)))),(1,{})],alive(2,.5,3,14,0,4),False)
C['watch']=(3.4,[(0,{}),(1,{})],both(alive(2,1,3,15,0,7),glance([(.0,0,0,0),(.10,-4,40,-6),(.34,-2,52,4),(.52,-4,-30,6),(.74,0,-44,-6),(.90,0,0,0)])),False)
hk=J_=M.J
lie=dict(aux=(0,0,0,1. if STAR==2 else 0),hips=(.10,-.50,-.06),body=(10,14,-80),chest=(4,4,-6),neck=(8,10,-6),head=(16,30,-86),jaw=(12,),tail=(4,0,0),fan=(6,),hold=(0,0),fL=(0,.10,.16,0,30),fR=(0,.04,.10,0,20),curl=(46,),wL=(20,-30,0,.62,-6,-6),wR=(-24,-40,0,.70,0,0) if not k1 else (0,0,0,0,0,0))
C['death']=(2.0,[(0,{}),(.13,A(hips=(0,.04,-.12),body=(-16,-8,-8),chest=(-6,0,0),head=(-24,-14,10),jaw=(30,),fan=(18,),**L_((26,-14,0,-.2,16,14)))),(.30,A(hips=(.04,-.12 if not AIR else -.30,-.04),body=(12,10,-18),head=(20,10,-16),jaw=(10,),**L_((-16,10,0,.1,14,16)))),(.42,A(hips=(.05,-.06 if not AIR else -.30,-.05),body=(-6,12,-26),head=(-8,16,-24),jaw=(24,),**L_((30,-10,0,-.1,-8,-10)))),(.62,lie),(.68,{**lie,'hips':(.10,-.46,-.06),'body':(10,14,-76)}),(.76,lie),(1,{**lie,'head':(20,32,-92),'jaw':(6,),'curl':(60,)})],both(turn(1.,3),crackle(2)),False)
if __name__=='__main__':run(tag,M,C,sys.argv[2].split(',') if len(sys.argv)>2 else None)
