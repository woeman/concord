# How Asag moves: a weight that has to be lifted before it can fall. python asag_moves.py STAR [clip,clip]
#   hips (x,y,z)   turn, spine, head (nod, turn, lean), each part of the pile against the one below     FR FL HR HL (one star) or FR FL H: a foot from where it stands (x, z, lift, toe down)
#   maw  how far the mouths open, degrees    spin  the ring of stones, degrees (the lower ring goes the other way)     aim  0 to 1: every stone comes round to the front     tip  the ring leans forward
#   kids (hop, throw): the small ones     heap 0 to 1: he comes apart      grip as in move.py
import sys,os,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from move import *
STAR=int(sys.argv[1]);tag=f'a{STAR}';I=json.load(open(tag+'.json'));Bn=json.load(open(tag+'-bones.json'));sin,cos=np.sin,np.cos;tau=2*np.pi
class P_:pass
P=P_();P.B=Bn['order'];P.UP=Bn['up'];P.J={k:np.array(v) for k,v in I['joints'].items()};J=P.J;LEG=Bn['legs'];FRONT=[k for k in LEG if k[0]=='F'];BACK=[k for k in LEG if k[0]=='H'];ax=lambda a,d:Rt.from_rotvec(np.radians(d)*n_(a)).as_matrix()
sm=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));bell=lambda x,c,w:np.exp(-((x-c)/w)**2)
class Cairn(Mover):
    BASE=dict(hips=(0,0,0),turn=(0,0,0),spine=(0,0,0),head=(0,0,0),grip=(1,),maw=(0,),spin=(0,),aim=(0,),tip=(0,),hop=(0,),toss=(0,),fall=(0,),heap=(0,),beat=(0,),**{k:(0,0,0,0) for k in LEG})
    def __init__(s,P,stand={}):s.P=P;s.J=P.J;s.UP=P.UP;s.chains=[];s.stand={**s.BASE,**stand};s.kids=P.B
    def solve(s,v):
        J=s.J;G={'root':np.eye(3)};X={'root':np.zeros(3)};at=lambda n:X[s.UP[n]]+G[s.UP[n]]@(J[n]-J[s.UP[n]])
        def put(n,R):X[n]=at(n);G[n]=R
        H=eu(v['turn']);G['hips']=H;X['hips']=J['hips']+v['hips'];h=float(v['heap'][0]);sp=eu(v['spine']);put('spine_01',H@part(sp,.5)@eu((9*h,8*h,-14*h)));put('spine_02',H@sp@eu((16*h,-10*h,24*h)));put('head',G['spine_02']@eu(v['head'])@eu((34*h,20*h,30*h)));k=float(v['grip'][0])
        for L in LEG:
            a,b,c=[J[f'leg_{L}_{i}'] for i in (1,2,3)];f=v[L];A=X['hips']+H@(a-J['hips']);ride=X['hips']+H@(c-J['hips'])+H@np.array([f[0],f[2],f[1]]);T=(c+[f[0],f[2],f[1]])*k+ride*(1-k);out=n_((c-J['hips'])*[1,0,1])
            T=T+out*[1,0,1]*h*.20;u0,f0=b-a,c-b;la,lb=np.linalg.norm(u0),np.linalg.norm(f0);W=T-A;l=np.linalg.norm(W);r=np.clip(l,abs(la-lb)+.03,(la+lb)*.998);n=n_(W);W=n*r;n0=n_(c-a);q0=n_(u0-n0*(u0@n0)) if np.linalg.norm(np.cross(u0,n0))>.02 else n_(out-n0*(out@n0));q=out+[0,.35,0] if STAR>1 else n_(out*[1.2,0,.4]+[0,.3,0])
            q=n_(q-n*(q@n));x=(r*r+la*la-lb*lb)/(2*r);y=np.sqrt(max(0,la*la-x*x));e=n*x+q*y;h0,h1=np.cross(q0,n0),np.cross(q,n);G[f'leg_{L}_1']=carry(u0,h0,e,h1);G[f'leg_{L}_2']=carry(f0,h0,W-e,h1);X[f'leg_{L}_1']=A;X[f'leg_{L}_2']=A+e;X[f'leg_{L}_3']=A+W;G[f'leg_{L}_3']=between(H,np.eye(3),k)@Rt.from_rotvec([np.radians(f[3]),0,0]).as_matrix()
        for i in range(Bn['kids']):      # they rock from foot to foot, each to a time of its own; hop is a loop's phase in turns
            w=tau*(float(v['hop'][0])+i*.37);t=float(v['toss'][0]);b=float(v['beat'][0]);d=np.clip(float(v['fall'][0])*1.8-i*.18,0,1)**2;R=eu((4*t-84*d*(1 if i%2 else -1),(10+8*b)*sin(w+1),(5+7*b)*sin(w)));put(f'child_{i}',R);put(f'child_{i}_top',R@eu((-16*sm(t,0,.5)*(t<=.5)-16*(t>.5)*(1-sm(t,.5,1))+30*bell(t,1,.22),-(8+8*b)*sin(w+1),-(6+6*b)*sin(w))))
        for i,(a,y,R_,r) in enumerate(Bn['orbs']):
            low=i>=5;S=float(v['spin'][0])*(-1 if low else 1);m=float(v['aim'][0]);w=eu((float(v['tip'][0])+2.5*sin(np.radians(S)*2+i),S,2.0*sin(np.radians(S)+i*2)));d0=n_([sin(a)*R_,y,cos(a)*R_]);d1=w@d0
            if m>0:g=n_([(i%5-2)*.20*(1 if not low else 1.25),-.42-.16*(i%3) if not low else -.62+.10*(i%2),1.]);w=part(least(d1,g),min(1,m*(1.06-.05*(i%4))))@w;d1=w@d0
            if h>0:g=n_([sin(a+S*.01),-1.15,cos(a+S*.01)]);w=part(least(d1,g),h)@w
            X[f'orb_{i}']=J[f'orb_{i}']+np.asarray(v['hips'])*[1,.72,1];G[f'orb_{i}']=w
        for i,(d,w) in enumerate(Bn['maws']):
            C=G[s.UP[f'maw_{i}_a']];o=float(v['maw'][0])*(1+.25*sin(i*2.1));put(f'maw_{i}_a',C@ax(np.cross(d,w),o));put(f'maw_{i}_b',C@ax(np.cross(d,w),-o*1.15))
        return G,X
M=Cairn(P);C={};one=STAR==1
def breathe(n=1,a=1.):
    def f(u,v):w=sin(tau*u*n);v['hips']=v['hips']+[0,-.012*a*(1+w)*.5,0];v['spine']=v['spine']+[1.0*a*w,1.4*a*sin(tau*u),.8*a*sin(tau*u+1)];v['head']=v['head']+[1.2*a*sin(tau*u*n-.8),-1.*a*sin(tau*u+.5),0];v['maw']=v['maw']+3.0*a*(1+sin(tau*u*n+.7));v['hop']=v['hop']+u*max(1,round(n*1.5))
    return f
def round_(turns,n=1,a=1.):      # the stones go right round in the length of the clip
    b=breathe(n,a)
    def f(u,v):b(u,v);v['spin']=v['spin']+360*turns*u
    return f
C['idle']=((6.4 if STAR==3 else 5.0),[(0,{}),(.3,dict(head=(1,-7,1))),(.55,dict(head=(-1,6,-1))),(.8,dict(head=(2,3,0))),(1,{})],round_(1,2),True)
def walk(u,v):
    if one:
        du,st=.68,.30
        for L,ph in (('HL',0),('FL',.25),('HR',.5),('FR',.75)):
            x=(u-ph)%1;z,y=(st*(.5-x/du),0) if x<du else (lambda q:(st*(q*q*(3-2*q)-.5),.105*sin(np.pi*q)))((x-du)/(1-du));v[L]=np.array([0,z,y,14*(y/.105)])
        v['hips']=np.array([.020*sin(tau*(u+.05)),-.015+.014*cos(2*tau*u),0]);v['turn']=np.array([1.2*sin(2*tau*u),3*sin(tau*(u-.1)),3.0*sin(tau*(u+.02))]);v['spine']=np.array([1.5*sin(2*tau*u+1),-5*sin(tau*(u-.1)),-3*sin(tau*u)]);v['head']=np.array([3+2*sin(2*tau*u+.6),0,1.5*sin(tau*u)]);return
    du,st=.70,.34      # three legs, one after another, and the tower sways over whichever is standing
    for L,ph in (('FL',0),('H',.333),('FR',.667)):
        x=(u-ph)%1;z,y=(st*(.5-x/du),0) if x<du else (lambda q:(st*(q*q*(3-2*q)-.5),.17*sin(np.pi*q)))((x-du)/(1-du));v[L]=np.array([0,z,y,12*(y/.17)])
    v['hips']=np.array([.045*sin(tau*(u-.12)),-.03+.018*cos(3*tau*u),0]);v['turn']=np.array([2+1.*sin(3*tau*u),5*sin(tau*(u-.1)),3.2*sin(tau*(u-.12))]);v['spine']=np.array([3+1.5*sin(3*tau*u+1),-8*sin(tau*(u-.1)),-5*sin(tau*(u-.16))]);v['head']=np.array([2*sin(3*tau*u+.6),-2*sin(tau*u),-2.5*sin(tau*(u-.2))]);v['spin']=v['spin']+16*sin(tau*u);v['maw']=v['maw']+5*(1+sin(3*tau*u));v['hop']=v['hop']+u*2;v['beat']=np.array([1.])
C['walk']=((1.15 if one else 1.45),[(0,{}),(1,{})],walk,True)
def shake(a,b,k=1.,n=9):      # what goes through him when he lands
    def f(u,v):
        w=(u>=a)*np.exp(-np.clip(u-a,0,1)/b);s=sin((u-a)*n*tau);v['hips']=v['hips']+[0,.014*k*w*s,0];v['spine']=v['spine']+[1.6*k*w*s,0,1.2*k*w*cos((u-a)*n*tau*.8)];v['head']=v['head']+[2.4*k*w*s,0,0]
    return f
if one:
    up2=dict(hips=(0,.10,-.13),turn=(-24,0,0),spine=(-9,0,0),head=(-10,0,0),HL=(.03,.04,0,0),HR=(-.03,.04,0,0))
    C['attack']=(1.10,[(0,{}),(.10,dict(hips=(0,-.09,-.05),turn=(5,0,0))),(.30,dict(**up2,FL=(0,.02,.44,20),FR=(0,.02,.40,20))),(.35,dict(**up2,FL=(0,.06,.47,16),FR=(0,.06,.43,16))),(.44,dict(hips=(0,-.12,.16),turn=(9,0,0),spine=(7,0,0),head=(9,0,0),FL=(.03,.24,0,0),FR=(-.03,.24,0,0))),(.62,dict(hips=(0,-.10,.13),turn=(7,0,0),spine=(5,0,0),head=(5,0,0),FL=(.03,.24,0,0),FR=(-.03,.24,0,0))),(.80,dict(FL=(0,.10,.05,8))),(.92,dict(FR=(0,.05,.04,8),FL=(0,0,0,0))),(1,{})],shake(.44,.09),False)
    C['attack2']=(1.10,[(0,{}),(.28,dict(hips=(0,-.07,-.20),turn=(7,0,0),spine=(9,0,0),head=(16,0,0))),(.34,dict(hips=(0,-.08,-.22),turn=(8,0,0),spine=(10,0,0),head=(18,0,0))),(.44,dict(hips=(0,.02,.26),turn=(-7,0,0),spine=(-6,0,0),head=(-20,0,0),FL=(.02,.16,0,0),FR=(-.02,.12,0,0))),(.58,dict(hips=(0,-.02,.20),turn=(-4,0,0),spine=(-3,0,0),head=(-12,0,0),FL=(.02,.16,0,0),FR=(-.02,.12,0,0))),(.80,dict(FL=(0,.06,.05,8),FR=(0,.05,0,0))),(1,{})],shake(.44,.08),False)
    C['attack3']=(1.00,[(0,{}),(.27,dict(hips=(.06,.02,-.07),turn=(-9,-10,-9),spine=(-4,-14,-6),head=(-4,8,0),FR=(-.12,.06,.42,24))),(.32,dict(FR=(-.14,.10,.46,18),spine=(-4,-16,-7))),(.42,dict(hips=(.0,-.08,.14),turn=(6,14,5),spine=(6,16,5),head=(6,-4,0),FR=(.24,.34,.03,0))),(.60,dict(hips=(.0,-.07,.11),turn=(4,12,4),spine=(4,14,4),FR=(.24,.32,0,0))),(.80,dict(FR=(.08,.12,.06,10))),(1,{})],shake(.42,.08,.8),False)
    C['attack4']=(1.20,[(0,{}),(.20,dict(hips=(0,-.20,0),spine=(5,0,0),head=(6,0,0))),(.36,dict(hips=(0,.22,.08),turn=(-6,0,0),spine=(-6,0,0),head=(-8,0,0),FL=(.0,.08,.17,10),FR=(.0,.08,.17,10),HL=(0,.06,.10,16),HR=(0,.06,.10,16))),(.46,dict(hips=(0,-.27,.13),turn=(3,0,0),spine=(5,0,0),head=(8,0,0),FL=(.10,.12,0,0),FR=(-.10,.12,0,0),HL=(.08,.05,0,0),HR=(-.08,.05,0,0))),(.62,dict(hips=(0,-.24,.12),FL=(.10,.12,0,0),FR=(-.10,.12,0,0),HL=(.08,.05,0,0),HR=(-.08,.05,0,0))),(.82,dict(FL=(.03,.04,.03,5),FR=(-.03,.04,0,0))),(1,{})],shake(.46,.10,1.3),False)
    C['cast']=(1.80,[(0,{}),(.14,dict(hips=(0,-.14,-.04),turn=(4,0,0),head=(8,0,0))),(.32,dict(hips=(0,.14,-.17),turn=(-30,0,0),spine=(-12,0,0),head=(-14,0,0),FL=(.10,.0,.60,10),FR=(-.10,.0,.60,10),HL=(.04,.05,0,0),HR=(-.04,.05,0,0))),(.385,dict(hips=(0,.16,-.17),turn=(-32,0,0),spine=(-13,0,0),head=(-16,0,0),FL=(.12,.04,.66,8),FR=(-.12,.04,.66,8),HL=(.04,.05,0,0),HR=(-.04,.05,0,0))),(.445,dict(hips=(0,-.16,.18),turn=(11,0,0),spine=(9,0,0),head=(12,0,0),FL=(.05,.26,0,0),FR=(-.05,.26,0,0))),(.68,dict(hips=(0,-.12,.14),turn=(8,0,0),spine=(6,0,0),head=(3,0,0),FL=(.05,.26,0,0),FR=(-.05,.26,0,0))),(.82,dict(FL=(.02,.10,.05,8),FR=(-.04,.22,0,0))),(.92,dict(FR=(0,.05,.04,8),FL=(0,0,0,0))),(1,{})],shake(.445,.12,1.6,14),False)
    C['hit']=(.50,[(0,{}),(.25,dict(hips=(-.04,-.03,-.09),turn=(-5,-7,-6),spine=(-6,-9,-5),head=(-8,-10,-4))),(.55,dict(hips=(-.02,-.03,-.04),turn=(-2,-3,-2),head=(-2,-4,0))),(1,{})],shake(.05,.2,.8,7),False)
    C['hit2']=(.55,[(0,{}),(.25,dict(hips=(.04,-.10,-.03),turn=(6,6,7),spine=(6,8,6),head=(12,10,6))),(.55,dict(hips=(.02,-.05,-.02),turn=(3,2,3),head=(4,4,2))),(1,{})],shake(.05,.2,.8,7),False)
    C['salute']=(2.2,[(0,{}),(.32,dict(hips=(0,-.13,.0),turn=(11,0,0),spine=(7,0,0),head=(14,0,0),FL=(.03,.12,0,0),FR=(-.03,.12,0,0))),(.62,dict(hips=(0,-.13,.0),turn=(11,0,0),spine=(7,0,0),head=(15,0,0),FL=(.03,.12,0,0),FR=(-.03,.12,0,0))),(.82,dict(FL=(0,.03,.04,5))),(1,{})],None,False)
    C['display']=(2.8,[(0,{}),(.24,dict(**up2,FL=(.06,.02,.44,16),FR=(-.06,.02,.36,16))),(.44,dict(**{**up2,'head':(-18,16,0)},FL=(.08,.04,.40,12),FR=(-.08,.02,.46,16))),(.52,dict(hips=(0,-.12,.06),turn=(6,0,0),spine=(4,0,0),head=(4,0,0),FL=(.03,.12,0,0),FR=(-.03,.12,0,0))),(.74,dict(hips=(0,-.05,.03),head=(-8,-10,0),FL=(.03,.12,0,0),FR=(-.03,.12,0,0))),(.88,dict(FL=(0,.03,.04,5))),(1,{})],shake(.52,.07,1.2,16),False)
    C['taunt']=(2.0,[(0,{}),(.16,dict(FR=(0,.05,.24,14),hips=(.03,0,-.03),turn=(-3,0,-3))),(.26,dict(FR=(0,.08,0,0),hips=(.0,-.05,.03),turn=(3,0,1))),(.40,dict(FR=(0,.05,.26,14),hips=(.03,0,-.03),turn=(-3,0,-3),head=(-6,0,6))),(.50,dict(FR=(0,.08,0,0),hips=(.0,-.05,.04),turn=(3,0,1))),(.72,dict(head=(-10,-12,10),FR=(0,.08,0,0))),(1,{})],shake(.5,.1,.6,12),False)
    C['watch']=(3.2,[(0,{}),(.2,dict(turn=(0,-10,0),spine=(0,-16,0),head=(-2,-15,6))),(.42,dict(turn=(0,-10,0),spine=(0,-16,0),head=(-2,-16,6))),(.56,dict(turn=(0,10,0),spine=(0,16,0),head=(-2,15,-6))),(.80,dict(turn=(0,10,0),spine=(0,16,0),head=(-2,16,-6))),(1,{})],breathe(.8,1),False)
    C['death']=(2.0,[(0,{}),(.10,dict(hips=(0,.02,-.08),turn=(-8,-5,-4),spine=(-8,-6,-4),head=(-12,-8,0))),(.26,dict(hips=(.03,-.15,-.02),turn=(6,3,9),spine=(4,2,6),head=(10,0,8),FL=(.06,.02,0,0))),(.38,dict(hips=(.02,-.11,-.02),turn=(3,2,4),heap=(.05,))),(.60,dict(hips=(.04,-.37,.03),turn=(5,3,11),heap=(.75,),FL=(.20,.12,0,0),FR=(-.20,.12,0,0),HL=(.18,-.10,0,0),HR=(-.18,-.10,0,0))),(.68,dict(hips=(.04,-.35,.03),heap=(.80,))),(.80,dict(hips=(.04,-.385,.03),turn=(5,3,12),heap=(1,),FL=(.22,.13,0,0),FR=(-.22,.13,0,0),HL=(.20,-.12,0,0),HR=(-.20,-.12,0,0))),(1,dict(hips=(.04,-.39,.03),turn=(5,3,12),heap=(1.03,),FL=(.22,.13,0,0),FR=(-.22,.13,0,0),HL=(.20,-.12,0,0),HR=(-.20,-.12,0,0)))],shake(.60,.09,1.4,13),False)
else:
    two=STAR==2
    def stomp(S):
        m=1 if S=='L' else -1;F='F'+S
        return (1.10,[(0,{}),(.28,{'hips':(-m*.12,.02,-.06),'turn':(-5,-m*4,-m*7),'spine':(-7,-m*8,-m*6),'head':(-6,0,-m*4),F:(m*.02,.16,.44,14),'spin':(-24,),'maw':(9,),'toss':(.4,)}),(.35,{'hips':(-m*.12,.03,-.06),'turn':(-6,-m*4,-m*8),'spine':(-9,-m*9,-m*7),F:(m*.02,.22,.50,8),'toss':(.5,)}),(.44,{'hips':(m*.03,-.17,.15),'turn':(9,m*5,m*3),'spine':(11,m*7,m*4),'head':(9,0,m*2),F:(m*.02,.36,0,0),'spin':(70,),'maw':(20,),'toss':(1,)}),(.62,{'hips':(m*.03,-.14,.12),'turn':(7,m*4,m*3),'spine':(8,m*5,m*3),'head':(4,0,0),F:(m*.02,.36,0,0),'spin':(150,),'maw':(8,)}),(.82,{F:(0,.14,.09,8),'spin':(290,)}),(1,{'spin':(360,),'toss':(0,)})],shake(.44,.09,1.1),False)
    C['attack']=stomp('R');C['attack2']=stomp('L')
    if two:      # the whole tower bows, and the top of it comes down on you
        C['attack3']=(1.00,[(0,{}),(.27,dict(hips=(0,.0,-.16),turn=(-7,0,0),spine=(-20,0,0),head=(-16,0,0),toss=(.4,))),(.32,dict(hips=(0,.0,-.17),turn=(-8,0,0),spine=(-22,0,0),head=(-18,0,0),toss=(.5,))),(.42,dict(hips=(0,-.20,.22),turn=(22,0,0),spine=(46,0,0),head=(28,0,0),toss=(1,))),(.58,dict(hips=(0,-.18,.19),turn=(19,0,0),spine=(40,0,0),head=(22,0,0))),(.80,dict(spine=(6,0,0),turn=(3,0,0))),(1,dict(toss=(0,)))],shake(.42,.08,1.2),False)
    else:      # he leans in with every mouth open, and shuts them
        C['attack3']=(1.00,[(0,{}),(.28,dict(hips=(0,.02,-.15),turn=(-8,0,0),spine=(-14,0,0),head=(-6,0,0),maw=(26,),spin=(-20,))),(.36,dict(hips=(0,-.05,.12),turn=(6,0,0),spine=(10,0,0),maw=(32,),spin=(10,))),(.42,dict(hips=(0,-.15,.27),turn=(14,0,0),spine=(22,0,0),head=(6,0,0),maw=(-7,),spin=(60,))),(.50,dict(maw=(4,))),(.60,dict(hips=(0,-.12,.20),turn=(10,0,0),spine=(15,0,0),maw=(-4,),spin=(130,))),(.82,dict(spin=(300,))),(1,dict(spin=(360,)))],shake(.42,.08,.8),False)
    C['attack4']=((1.20),[(0,{}),(.20,dict(hips=(0,-.20,0),spine=(4,0,0),aim=(0,),tip=(-8,),toss=(.2,))),(.36,dict(hips=(0,.05,-.05),turn=(-6,0,0),spine=(-14,0,0),head=(-10,0,0),maw=(20,),aim=(.10,),tip=(-22,),toss=(.5,),spin=(20,))),(.46,dict(hips=(0,-.30,.12),turn=(11,0,0),spine=(18,0,0),head=(12,0,0),maw=(10,),aim=(1,),tip=(0,),toss=(1,),spin=(40,))),(.60,dict(hips=(0,-.27,.10),turn=(9,0,0),spine=(14,0,0),aim=(.92,),spin=(60,))),(.84,dict(aim=(.1,),spin=(230,))),(1,dict(aim=(0,),spin=(360,),toss=(0,)))],shake(.46,.10,1.4),False)
    C['cast']=(1.80,[(0,{}),(.14,dict(hips=(0,-.24,0),turn=(3,0,0),spine=(8,0,0),head=(8,0,0),maw=(-5,),spin=(-30,),toss=(.1,))),(.33,dict(hips=(0,.06,-.06),turn=(-5,0,0),spine=(-17,0,0),head=(-14,0,0),maw=(30,),spin=(150,),tip=(-12,),toss=(.5,),FL=(0,0,0,0))),(.39,dict(hips=(0,.07,-.06),turn=(-5,0,0),spine=(-19,0,0),head=(-16,0,0),maw=(33,),spin=(230,),tip=(-16,),toss=(.5,))),(.445,dict(hips=(0,-.34,.10),turn=(9,0,0),spine=(17,0,0),head=(13,0,0),maw=(24,),spin=(300,),tip=(6,),toss=(1,),FL=(.06,.10,0,0),FR=(-.06,.10,0,0),H=(0,-.06,0,0))),(.66,dict(hips=(0,-.26,.08),turn=(6,0,0),spine=(10,0,0),head=(5,0,0),maw=(16,),spin=(470,),FL=(.06,.10,0,0),FR=(-.06,.10,0,0),H=(0,-.06,0,0))),(.84,dict(FL=(.02,.04,.05,6),FR=(-.05,.08,0,0),spin=(650,),tip=(0,))),(.93,dict(FR=(0,.02,.04,6),FL=(0,0,0,0))),(1,dict(spin=(720,),toss=(0,)))],shake(.445,.13,1.6,14),False)
    C['hit']=(.52,[(0,{}),(.25,dict(hips=(-.05,-.05,-.09),turn=(-4,-6,-5),spine=(-10,-9,-7),head=(-9,-6,-6),spin=(-14,),maw=(8,))),(.55,dict(hips=(-.02,-.03,-.04),spine=(-3,-3,-2),spin=(-6,))),(1,{})],shake(.05,.2,.9,7),False)
    C['hit2']=(.57,[(0,{}),(.25,dict(hips=(.05,-.12,-.02),turn=(5,5,6),spine=(11,8,8),head=(12,6,6),spin=(16,),maw=(10,))),(.55,dict(hips=(.02,-.05,-.01),spine=(4,3,3),spin=(6,))),(1,{})],shake(.05,.2,.9,7),False)
    C['salute']=(2.4,[(0,{}),(.32,dict(hips=(0,-.12,.0),turn=(8,0,0),spine=(24,0,0),head=(16,0,0),tip=(14,),spin=(100,),toss=(0,))),(.62,dict(hips=(0,-.12,.0),turn=(8,0,0),spine=(24,0,0),head=(17,0,0),tip=(14,),spin=(230,))),(1,dict(spin=(360,)))],None,False)
    C['display']=(3.0,[(0,{}),(.14,dict(hips=(0,-.16,0),spine=(6,0,0),maw=(-4,))),(.34,dict(hips=(0,.06,-.03),turn=(-3,0,0),spine=(-13,0,0),head=(-12,0,0),maw=(27,),spin=(200,),tip=(-10,),toss=(.4,))),(.50,dict(hips=(0,.06,-.03),spine=(-14,14,0),head=(-12,8,0),maw=(31,),spin=(420,),toss=(.5,))),(.64,dict(hips=(0,.05,-.03),spine=(-14,-14,0),head=(-12,-8,0),maw=(28,),spin=(560,),tip=(-10,))),(.76,dict(hips=(0,-.16,.03),turn=(3,0,0),spine=(6,0,0),head=(5,0,0),maw=(4,),spin=(640,),toss=(.6,))),(1,dict(spin=(720,),toss=(0,)))],shake(.76,.07,.9,16),False)
    C['taunt']=(2.0,[(0,{}),(.18,dict(FR=(0,.06,.30,12),hips=(.10,.0,-.02),turn=(-2,0,4),spine=(-4,0,5),maw=(8,),beat=(1,),hop=(.5,))),(.28,dict(FR=(0,.10,0,0),hips=(.0,-.10,.03),turn=(3,0,-1),spine=(6,0,-2),maw=(18,))),(.44,dict(FR=(0,.06,.32,12),hips=(.10,.0,-.02),turn=(-2,0,4),spine=(-4,0,5),beat=(1,))),(.54,dict(FR=(0,.10,0,0),hips=(.0,-.10,.03),turn=(3,0,-1),spine=(6,0,-2),maw=(18,))),(.76,dict(FR=(0,.10,0,0),head=(-6,-10,8),spine=(-6,-6,4),maw=(6,),beat=(1,))),(.88,dict(FR=(0,.03,.05,6))),(1,dict(beat=(0,),hop=(3,),spin=(360,)))],shake(.54,.1,.6,12),False)
    C['watch']=(3.4,[(0,{}),(.2,dict(turn=(0,-9,0),spine=(0,-24,0),head=(-3,-20,3))),(.42,dict(turn=(0,-9,0),spine=(0,-25,0),head=(-3,-22,3))),(.56,dict(turn=(0,9,0),spine=(0,24,0),head=(-3,20,-3))),(.80,dict(turn=(0,9,0),spine=(0,25,0),head=(-3,22,-3))),(1,{})],round_(1,.8),False)
    sp=dict(FL=(.16,.10,0,0),FR=(-.16,.10,0,0),H=(0,-.16,0,0));low=-.86 if two else -.62
    C['death']=(2.1,[(0,{}),(.10,dict(hips=(0,.03,-.07),turn=(-5,-4,-3),spine=(-12,-6,-5),head=(-14,-6,0),maw=(26,),spin=(-20,))),(.26,dict(hips=(.05,-.20,-.02),turn=(5,3,7),spine=(8,4,10),head=(10,0,10),maw=(12,),spin=(30,),fall=(.1,))),(.38,dict(hips=(.03,-.16,-.02),turn=(3,2,3),spine=(2,2,3),heap=(.06,),spin=(60,),maw=(18,))),(.62,dict(hips=(.05,low+.03,.05),turn=(8,4,13),spine=(10,3,12),heap=(.80,),maw=(4,),spin=(95,),fall=(.7,),**sp)),(.69,dict(hips=(.05,low+.06,.05),heap=(.84,),**sp)),(.80,dict(hips=(.05,low,.05),turn=(9,4,15),spine=(12,3,14),heap=(1,),fall=(1,),spin=(100,),maw=(0,),**sp)),(1,dict(hips=(.05,low-.01,.05),turn=(9,4,15),spine=(12,3,14),heap=(1.02,),fall=(1,),spin=(100,),maw=(0,),**sp))],shake(.62,.09,1.5,13),False)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    def one_(n):T,k,e,l=C[n];return n,M.clip(T,k,e,l)
    with ProcessPoolExecutor(4,mp_context=mp.get_context('fork')) as ex:write(tag,C,dict(ex.map(one_,sys.argv[2].split(',') if len(sys.argv)>2 else list(C))),J)
