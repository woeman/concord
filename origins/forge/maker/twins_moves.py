# How the Twins of Ain Ghazal move: python twins_moves.py STAR [clip,clip]. They are plaster: they rock from foot to foot with stiff knees, swing
# their arms like clubs, and fall like a statue pushed over. Only the heads are quick, and all of them stare at the same thing when it counts.
import sys,os,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from move import *
from scipy.spatial import ConvexHull
STAR=int(sys.argv[1]);tag=f'w{STAR}';P=figure(tag);J=P.J;tau=2*np.pi;S_=np.sin;ss=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));C={}
EXH=[b for b in P.B if b.startswith('head_')];NE=len(EXH);CL=[b for b in P.B if b.startswith('clod_')];HP=[b for b in P.B if b.startswith('heap_')];ST=[b for b in P.B if b.startswith('stump_')]
def hull():
    V=[]
    for p in json.load(open(tag+'.json'))['parts']:
        if p['key'].split('|')[1] in ('body','head'):V.append(np.fromfile(p['file']+'.P','<f4').reshape(-1,3))
    V=np.vstack(V).astype(float);return V[ConvexHull(V).vertices]
HULL=hull();HY=J['hips'][1];K=HY/.53
class Plaster(Mover):
    BASE={**Mover.BASE,'H':(0,)*(3*max(NE,1)),'lev':(0,),'out':(0,),'drop':(0,),'trail':(0,),'wave':(0,),'st':(0,0),'churn':(0,),'fall':(0,)}
    def solve(s,v):
        a=np.radians(float(v['fall'][0]))
        if a:v=dict(v);v['turn']=v['turn']+[-np.degrees(a),0,0];v['hips']=v['hips']+[0,HY*(np.cos(a)-1),-HY*np.sin(a)-.10*S_(a)];v['head']=v['head']+[-np.degrees(a),0,0]
        if abs(v['turn'][0])>25:v['hips']=v['hips'].copy();low=((HULL-J['hips'])@eu(v['turn']).T)[:,1].min();v['hips'][1]=max(v['hips'][1],-low-HY-.01)
        G,X=super().solve(v);J_=s.J;Cs=G['spine_03'];w=float(v['wave'][0])
        for i,b in enumerate(EXH):
            n=b.replace('head','neck');h=eu(v['head']+v['H'][3*i:3*i+3]);X[n]=X['spine_03']+Cs@(J_[n]-J_['spine_03']);G[n]=between(Cs,h,.45);X[b]=X[n]+G[n]@(J_[b]-J_[n]);G[b]=h
        for i,b in enumerate(ST):G[b]=G['hips']@eu((float(v['st'][i]),0,0))
        gr=float(v['drop'][0]);lv,ou,tr=[float(v[k][0]) for k in ('lev','out','trail')]
        for i,b in enumerate(CL):
            p=i*.618;j=J_[b].copy();d=n_(j*[1,0,1]+[0,0,.05]);q=j+np.array([0,.045*S_(tau*(w+p)),0])+d*ou*(.35+.2*np.modf(p)[0])+np.array([0,1.,0])*lv*(.35+.5*np.modf(p*1.7)[0]);q[2]-=tr*(.10+.16*np.modf(p*2.3)[0]);q[0]+=X['hips'][0]*.5;f=np.clip(gr*1.4-.4*np.modf(p)[0],0,1)**2;q[1]=q[1]*(1-f)+.04*f;q=q+d*.25*f;X[b]=q
            G[b]=Rt.from_rotvec(n_([np.cos(i*2.1),1.,S_(i*1.3)])*tau*w*(1 if i%2 else -1)+np.array([1.5,0,.6])*(lv+ou*.7)*(1-f)).as_matrix()
        ch=float(v['churn'][0])
        for i,b in enumerate(HP):p=i*.37;X[b]=J_[b]+np.array([0,.045*ch*abs(S_(np.pi*(w*2+p)))-.012*ch,-.05*ch-.02*tr]);G[b]=eu((9*ch*S_(tau*(w+p)),7*ch*S_(tau*(w+p*2)),8*ch*np.cos(tau*(w+p))))
        return G,X
def arm(S):
    m=np.array([1 if S=='L' else -1,1,1]);a,b,c=[J[f'arm_{S}_0{i}'] for i in (1,2,3)];l=np.linalg.norm(b-a)+np.linalg.norm(c-b);n=n_(c-a);q=(b-a)-n*((b-a)@n);return tuple((c-a)*m/l),tuple(n_(q)*m)
(R0,Rp0),(L0,Lp0)=arm('R'),arm('L');FX={S:abs(J[f'leg_{S}_03'][0]) for S in 'LR'};foot=lambda S,z=0,up=0,x=0,tn=0,heel=0:(FX[S]+x*K,z*K,up*K,tn,heel)
M=Plaster(P,stand=dict(R=R0,L=L0,Rp=Rp0,Lp=Lp0,Rg=(0,),Lg=(0,),fR=foot('R'),fL=foot('L')))
hs=lambda *a:tuple(np.resize(np.array(a,float).ravel(),3*max(NE,1)))
def each(f):return tuple(np.array([f(i) for i in range(max(NE,1))],float).ravel())      # one pose a head
def live(n=1,k=1.,br=2):
    def f(u,v):
        v['wave']=v['wave']+u*n;b=S_(tau*u*br);v['turn']=v['turn']+np.array([.5*b,.7*S_(tau*u),.6*S_(tau*u)])*k;v['spine']=v['spine']+np.array([-.7*b,0,0])*k;v['R']=v['R']+np.array([.010*b,0,.012*S_(tau*u-.6)]);v['L']=v['L']+np.array([.010*b,0,-.012*S_(tau*u-.6)]);v['st']=v['st']+np.array([2.5*S_(tau*u),-2.5*S_(tau*u+1)])
        if NE:v['H']=v['H']+np.array([(1.2*S_(tau*u*br+i*1.9),2.2*S_(tau*u+i*2.3),1.5*S_(tau*u+i*1.1)) for i in range(NE)]).ravel()*k
    return f
def go(n=1):return lambda u,v:v.__setitem__('wave',v['wave']+u*n)
def shake(a,b,k,n=1):
    def f(u,v):w=ss(u,a,a+.04)*(1-ss(u,b,b+.08));v['wave']=v['wave']+u*n;v['turn']=v['turn']+np.array([.7*S_(u*150),0,.8*S_(u*121)])*k*w
    return f
yw=(26,-22,14,-12)
C['idle']=(5.6,[(0,{}),(.16,dict(head=(0,16,2),H=each(lambda i:(0,-yw[i],-2)))),(.36,dict(head=(1,18,2),H=each(lambda i:(0,-yw[i]*1.1,-2)))),(.46,dict(head=(1,-14,-2),H=each(lambda i:(0,yw[i]*.8,2)))),(.70,dict(head=(1,-15,-3),H=each(lambda i:(0,yw[i]*.9,3)))),(.80,dict(head=(-1,0,0),H=hs(0,0,0))),(1,{})],live(1,1.),True)
def walk(u,v):
    sd,duty={1:.46,2:.42,3:.38}[STAR],.60
    for q,ph in (('L',0.),('R',.5)):
        t=(u+ph)%1
        if t<duty:k=t/duty;v['f'+q]=np.array(foot(q,sd*(.5-k),0,heel=10*ss(k,.8,1.)))
        else:k=(t-duty)/(1-duty);v['f'+q]=np.array(foot(q,sd*(-.5+ss(k,0,1)),.11*S_(np.pi*k)**1.2,.02*S_(np.pi*k),heel=10*(1-k)**1.5-10*S_(np.pi*k)*k))
    a=np.cos(tau*u);r=np.cos(tau*(u-.30));side={1:.075,2:.085,3:.075}[STAR]*K
    v['hips']=np.array([side*r,(-.030+.012*np.cos(2*tau*(u-.06)))*K,0]);v['turn']=np.array([3.5+1.*S_(2*tau*u),-12*a,(7.5,7.,6.)[STAR-1]*r]);v['spine']=np.array([1.,16*a,-7.*r]);v['head']=np.array([1.5*S_(2*tau*u+1),2*a,-2.5*r])
    v['R']=np.array(R0)+np.array([.03,.03,.24*a]);v['L']=np.array(L0)+np.array([.03,.03,-.24*a]);v['wave']=v['wave']+u;v['trail']=np.array([1.]);v['churn']=np.array([1.]);v['st']=np.array([-20*a,20*a])
    if NE:v['H']=np.array([(1.5*S_(2*tau*u+i),3*S_(tau*u+i*1.7),2*S_(tau*u+i*2.1)) for i in range(NE)]).ravel()
C['walk']=((1.05,1.2,1.5)[STAR-1],[(0,{})],walk,True)
def club(S):      # one stiff arm goes right back over the shoulder and comes down
    o='L' if S=='R' else 'R';m=1 if S=='R' else -1;O0=L0 if S=='R' else R0
    a={'hips':(-.05*m*K,-.03*K,-.05*K),'turn':(-5,-20*m,5*m),'spine':(-6,-16*m,3*m),'head':(2,8*m,0),S:(.42,.80,-.25),S+'p':(1,-.1,-.5),o:(O0[0]+.10,O0[1]+.12,.30),'f'+o:foot(o,.10,0),'f'+S:foot(S,-.05),'st':(8,-8)}
    b={'hips':(.05*m*K,-.075*K,.11*K),'turn':(11,20*m,-4*m),'spine':(13,18*m,-3*m),'head':(5,-6*m,0),S:(-.05,-.22,.96),S+'p':(1,.2,0),o:(O0[0]+.15,O0[1]+.12,-.40),'f'+o:foot(o,.20),'f'+S:foot(S,-.06,heel=14),'st':(-14,14),'H':hs(3,0,2*m)}
    return (1.1,[(0,{}),(.30,a),(.37,{**a,S:(.40,.86,-.32)}),(.46,b),(.56,{**b,S:(-.08,-.45,.88)}),(1,{})],shake(.45,.52,.8),False)
C['attack']=club('R');C['attack2']=club('L')
a=dict(hips=(0,-.02*K,-.07*K),turn=(-9,0,0),spine=(-13,0,0),head=(-4,0,0),R=(.22,.92,-.15),L=(.22,.92,-.15),Rp=(1,0,-.4),Lp=(1,0,-.4),fR=foot('R',-.05),fL=foot('L',.12),H=hs(-3,0,0),st=(8,8));b=dict(hips=(0,-.12*K,.13*K),turn=(17,0,0),spine=(20,0,0),head=(9,0,0),R=(-.12,-.42,.88),L=(-.12,-.42,.88),Rp=(1,.2,0),Lp=(1,.2,0),fR=foot('R',-.06,heel=18),fL=foot('L',.24),H=hs(4,0,0),st=(-16,-16),churn=(1.5,))
C['attack3']=(1.2,[(0,{}),(.32,a),(.38,{**a,'R':(.20,.95,-.22),'L':(.20,.95,-.22)}),(.46,b),(.58,{**b,'churn':(.4,)}),(1,{})],shake(.45,.55,1.2),False)
a=dict(hips=(0,-.05*K,-.10*K),turn=(-12,10,3),spine=(-10,6,0),head=(-14,0,0),R=(.35,-.80,-.42),L=(.35,-.80,-.42),fL=foot('L',.14,.05),H=hs(-16,0,0));b=dict(hips=(0,-.09*K,.20*K),turn=(20,-6,-3),spine=(18,-4,0),head=(34,0,0),R=(.45,-.72,-.52),L=(.45,-.72,-.52),fL=foot('L',.28),fR=foot('R',-.08,heel=22),H=hs(33,0,0),st=(-18,-18))      # with the head, or with all of them
C['attack4']=(1.1,[(0,{}),(.30,a),(.37,{**a,'head':(-17,0,0),'H':hs(-18,0,0)}),(.46,b),(.57,{**b,'head':(26,0,0)}),(1,{})],shake(.45,.52,.8),False)
wide=dict(R=(.86,.10,.42),L=(.86,.10,.42),Rp=(.3,-1,-.2),Lp=(.3,-1,-.2))
C['cast']=(1.8,[(0,{}),(.18,dict(hips=(0,-.08*K,0),turn=(8,0,0),spine=(9,0,0),head=(16,0,0),H=each(lambda i:(16,yw[i]*.5,0)),R=(.02,-.62,.55),L=(.02,-.62,.55),Rp=(1,-.2,0),Lp=(1,-.2,0))),(.40,dict(hips=(0,0,-.02*K),turn=(-3,0,0),spine=(-6,0,0),head=(-5,0,0),H=each(lambda i:(-5,yw[i],0)),lev=(.5,),**wide)),(.50,dict(hips=(0,.0,-.02*K),turn=(-4,0,0),spine=(-7,0,0),head=(-6,0,0),H=each(lambda i:(-6,yw[i],0)),lev=(.8,),out=(.2,),fL=foot('L',.04,.12),**wide)),(.56,dict(hips=(0,-.07*K,.05*K),turn=(5,0,0),spine=(5,0,0),head=(5,0,0),H=hs(5,0,0),lev=(1.,),out=(.7,),fL=foot('L',.12),churn=(1.2,),R=(.62,-.35,.62),L=(.62,-.35,.62),Rp=(1,-.3,0),Lp=(1,-.3,0))),(.78,dict(hips=(0,-.065*K,.05*K),turn=(4,0,0),spine=(4,0,0),head=(5,0,0),H=hs(5,0,0),lev=(.8,),out=(.5,),fL=foot('L',.12),churn=(.2,),R=(.60,-.38,.62),L=(.60,-.38,.62),Rp=(1,-.3,0),Lp=(1,-.3,0))),(1,{})],shake(.55,.68,1.),False)
C['hit']=(.5,[(0,{}),(.24,dict(hips=(.02*K,-.02*K,-.07*K),turn=(-9,-10,5),spine=(-7,-8,3),head=(-12,-12,6),H=each(lambda i:(-14+3*i,10-6*i,4)),R=(R0[0]+.16,R0[1]+.12,.22),L=(L0[0]+.12,L0[1]+.1,.30),fR=foot('R',-.10),churn=(.8,),st=(12,10))),(.6,dict(turn=(2.5,2,-1),head=(4,3,-1))),(1,{})],go(),False)
C['hit2']=(.55,[(0,{}),(.26,dict(hips=(-.05*K,-.05*K,.0),turn=(7,14,-8),spine=(8,8,-5),head=(12,14,-8),H=each(lambda i:(12,-8+7*i,-6)),R=(R0[0]+.08,R0[1]+.08,.18),L=(L0[0]+.20,L0[1]+.14,-.10),churn=(.8,),st=(-10,8))),(.62,dict(turn=(-2,-2,2),head=(-3,-3,2))),(1,{})],go(),False)
C['salute']=(2.4,[(0,{}),(.32,dict(hips=(0,-.05*K,-.05*K),turn=(17,0,0),spine=(17,0,0),head=(34,0,0),H=hs(34,0,0),R=(-.02,-.55,.62),L=(-.02,-.55,.62),Rp=(1,-.2,0),Lp=(1,-.2,0))),(.62,dict(hips=(0,-.05*K,-.05*K),turn=(17,0,0),spine=(18,0,0),head=(36,0,0),H=hs(36,0,0),R=(-.02,-.55,.62),L=(-.02,-.55,.62),Rp=(1,-.2,0),Lp=(1,-.2,0))),(1,{})],go(),False)
C['display']=(2.8,[(0,{}),(.16,dict(hips=(0,-.09*K,0),turn=(8,0,0),spine=(12,0,0),head=(18,0,0),H=hs(18,0,0),R=(.05,-.80,.35),L=(.05,-.80,.35))),(.36,dict(hips=(0,0,.0),turn=(-4,0,0),spine=(-9,0,0),head=(-9,0,0),H=hs(-9,0,0),lev=(1.,),out=(.5,),R=(.60,.76,.05),L=(.60,.76,.05),Rp=(1,-.2,-.3),Lp=(1,-.2,-.3),churn=(.6,))),(.52,dict(turn=(-4,8,0),spine=(-9,6,0),head=(-7,20,0),H=hs(-7,20,0))),(.68,dict(turn=(-4,-8,0),spine=(-9,-6,0),head=(-7,-20,0),H=hs(-7,-20,0),lev=(.9,),out=(.5,),R=(.60,.76,.05),L=(.60,.76,.05),Rp=(1,-.2,-.3),Lp=(1,-.2,-.3),churn=(.4,))),(.84,dict(turn=(3,0,0),spine=(4,0,0),head=(4,0,0),H=hs(4,0,0),lev=(0,),out=(0,))),(1,{})],shake(.34,.60,.6,2),False)
C['taunt']=(2.2,[(0,{}),(.14,dict(head=(-4,30,0),H=each(lambda i:(-4,-30+12*i,0)))),(.30,dict(head=(-4,30,0),H=each(lambda i:(-4,-30+12*i,0)))),(.38,dict(hips=(0,-.04*K,.04*K),turn=(8,0,0),spine=(9,0,0),head=(3,0,0),H=hs(3,0,0),R=(.40,-.76,-.25),L=(.40,-.76,-.25))),(.56,dict(hips=(0,-.05*K,.07*K),turn=(11,0,0),spine=(12,0,0),head=(4,0,14),H=each(lambda i:(4,0,-14 if i%2==0 else 14)),R=(.42,-.74,-.30),L=(.42,-.74,-.30))),(.74,dict(hips=(0,-.05*K,.07*K),turn=(11,0,0),spine=(12,0,0),head=(4,0,-14),H=each(lambda i:(4,0,14 if i%2==0 else -14)),R=(.42,-.74,-.30),L=(.42,-.74,-.30))),(1,{})],go(),False)
C['watch']=(3.4,[(0,{}),(.2,dict(turn=(0,-6,0),head=(2,-28,2),H=each(lambda i:(2,-26+9*i,2)))),(.42,dict(turn=(0,-6,0),head=(1,-30,2),H=each(lambda i:(1,-28+9*i,2)))),(.62,dict(turn=(0,6,0),head=(2,28,-2),H=each(lambda i:(2,26-9*i,-2)))),(.84,dict(turn=(0,6,0),head=(1,30,-2),H=each(lambda i:(1,28-9*i,-2)))),(1,{})],live(1,.6,1),False)
C['death']=(2.1,[(0,{}),(.10,dict(turn=(8,4,3),head=(12,0,4),H=hs(12,0,-4),grip=(1,),fall=(0,))),(.20,dict(turn=(-3,-2,-6),head=(-4,0,-4),H=hs(-4,0,4),grip=(1,))),(.30,dict(turn=(-2,2,4),head=(2,0,2),grip=(.4,),fall=(5,))),(.36,dict(turn=(0,0,2),grip=(0,),fall=(13,))),(.55,dict(turn=(0,0,0),head=(-4,0,0),H=hs(-4,0,0),fall=(89,),grip=(0,),R=(R0[0]+.10,R0[1],.10),L=(L0[0]+.10,L0[1],.10),drop=(.2,))),(.61,dict(turn=(0,0,1.5),fall=(84,),grip=(0,),head=(4,0,0),H=hs(4,0,0))),(.68,dict(turn=(0,0,-1),fall=(90,),grip=(0,),head=(0,10,0),H=hs(0,-8,0),drop=(1.,),R=(R0[0]+.12,R0[1],-.05),L=(L0[0]+.12,L0[1],-.05))),(.76,dict(turn=(0,0,0),fall=(90,),head=(0,14,3),H=hs(0,-12,-3))),(1,dict(turn=(0,0,0),fall=(90,),grip=(0,),head=(0,15,4),H=hs(0,-13,-3),drop=(1.,),R=(R0[0]+.12,R0[1],-.05),L=(L0[0]+.12,L0[1],-.05)))],go(),False)
run(tag,M,C,sys.argv[2].split(',') if len(sys.argv)>2 else None,slide=CL+HP)
