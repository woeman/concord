# How the bee moves: python bee_moves.py STAR [clip,clip]. One and two stars walk on six legs, three and three, and lift off to sting.
# The queen never lands: she hangs on her wings, her legs trail, and the swarm turns round her.
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from move import *
STAR=int(sys.argv[1]);tag=f'e{STAR}';P=figure(tag);J=P.J;tau=2*np.pi;S_=np.sin;ss=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));C={}
FEET=[S+q for S in 'LR' for q in 'fmb'];z={1:.5,2:1.,3:1.}[STAR];TOE={k:J[f'leg_{k}_3'] for k in FEET}
class Bee(Mover):
    # body, head, tail (nod, turn, lean); tail curls down and under with nod. wf wb: fore and hind wings (up, back toward the tail, twist). feet: each (out, forward, lift) from where it rests; grip 1 on the floor, 0 with the body; tuck how far the legs fold; feel the feelers (up, apart); buzz how wide the wings beat; hum counts beats
    BASE=dict(hips=(0,0,0),body=(0,0,0),head=(0,0,0),jaw=(0,),tail=(0,0,0),wf=(0,0,0),wb=(0,0,0),grip=(1 if STAR<3 else 0,),tuck=(0,),reach=(0,),feel=(0,0),buzz=(0,),hum=(0,),orb=(0,),wide=(0,),rise=(0,),**{f'f{k}':(0,0,0) for k in FEET})
    def __init__(s,P,chains=(),stand={}):s.P=P;s.J=P.J;s.UP=P.UP;s.chains=list(chains);s.stand={**s.BASE,**stand};s.kids=[b for b in P.B if b not in {q for c in s.chains for q in c['bones']}]
    def solve(s,v):
        J=s.J;G={'root':np.eye(3)};X={'root':np.zeros(3)};at=lambda n:X[s.UP[n]]+G[s.UP[n]]@(J[n]-J[s.UP[n]])
        def put(n,R):X[n]=at(n);G[n]=R
        T=eu(v['body']);G['hips']=T;X['hips']=J['hips']+v['hips'];hd=eu(v['head']);put('head',T@hd)
        for S,m in (('L',1),('R',-1)):
            put(f'jaw_{S}',G['head']@eu((0,16*m*float(v['jaw'][0]),0)))
            a,b=v['feel'];
            for i,k in ((1,.5),(2,.3),(3,.35)):put(f'ant_{S}_{i}',G[s.UP[f'ant_{S}_{i}']]@eu((-a*k,b*k*m,0)))
        tl=v['tail'];sg=1 if STAR<3 else -1
        for i,k in ((1,.34),(2,.26),(3,.24),(4,.22)):put(f'abd_{i}',G[s.UP[f'abd_{i}']]@eu((-tl[0]*k*sg if STAR<3 else tl[0]*k,-tl[1]*k,tl[2]*k)))
        B=float(v['buzz'][0]);h=float(v['hum'][0])
        for S,m in (('L',1),('R',-1)):
            for q,w,lag in (('f',v['wf'],0.),('b',v['wb'],.9)):
                o=J[f'wing_{S}{q}_1'];d=n_(J[f'wing_{S}{q}_2']-o);ax=UPB;fw=FWB;beat=B*S_(tau*h-lag);tip=B*S_(tau*h-lag-1.2)      # up: about the body's length; back: about its own upright
                R=Rt.from_rotvec(fw*np.radians((w[0]+beat)*m)).as_matrix()@Rt.from_rotvec(ax*np.radians(-w[1]*m)).as_matrix()@Rt.from_rotvec(d*np.radians(w[2]*m+tip*.5*m)).as_matrix();put(f'wing_{S}{q}_1',T@R);put(f'wing_{S}{q}_2',G[f'wing_{S}{q}_1']@Rt.from_rotvec(fw*np.radians((tip*.55+w[0]*.10)*m)).as_matrix())
        for k in FEET:
            S,q=k;m=1 if S=='L' else -1;a,b,c=[J[f'leg_{k}_{i}'] for i in (1,2,3)];X[f'leg_{k}_1']=A=X['hips']+T@(a-J['hips']);f=v['f'+k];g=float(v['grip'][0]);tk=float(v['tuck'][0]);re=float(v['reach'][0]);off=np.array([f[0]*m,f[2],f[1]]);rest=c+off*1.
            fold=c+(np.array([-.16*m,.36,-.02])*z if q!='b' else np.array([-.14*m,.20,-.10])*z) if STAR<3 else c+np.array([.02*m,.30,-.02]);far=c+(np.array([-.10*m,.22,.34])*z if q=='f' else np.array([-.04*m,.12,.26])*z if q=='m' else np.array([0,.05,.12])*z)
            loose=c+(fold-c)*tk+(far-c)*re+off;loose=X['hips']+T@(loose-J['hips']);to=rest*g+loose*(1-g)
            u0,f0=b-a,c-b;la,lb=np.linalg.norm(u0),np.linalg.norm(f0);r=to-A;D=np.clip(np.linalg.norm(r),abs(la-lb)+.03*z,(la+lb)*.995);n=n_(r);qv=T@(b-(a+c)/2) if STAR==3 else (T@np.array([m*.45,1.,{'f':.35,'m':0,'b':-.35}[q]]));qv=n_(qv-n*(qv@n));x=(D*D+la*la-lb*lb)/(2*D);y=np.sqrt(max(0,la*la-x*x));e=n*x+qv*y;W=n*D
            n0=n_(c-a);q0=n_(u0-n0*(u0@n0));h0,h1=np.cross(q0,n0),np.cross(qv,n);G[f'leg_{k}_1']=carry(u0,h0,e,h1);G[f'leg_{k}_2']=carry(f0,h0,W-e,h1);X[f'leg_{k}_2']=A+e;X[f'leg_{k}_3']=A+W
            G[f'leg_{k}_3']=between(between(G[f'leg_{k}_2'],T,.35)@eu((25*tk,0,0)),eu((float(f[2])/z*50,0,0)),g)
        if STAR==3:
            for i in range(5):
                o=float(v['orb'][0]);w=float(v['wide'][0]);n=f'orbit_{i}';G[n]=eu((5*S_(tau*(o*3+i*.21)),o*360,5*S_(tau*(o*2+i*.33))));X[n]=J[n]+np.array([0,.04*S_(tau*(o*4+i*.2))+float(v['rise'][0])*(.2+.12*i),0])+.25*v['hips']
        for n in s.kids:
            if n not in G:put(n,G[s.UP[n]])
        return G,X
a_=np.radians({1:4,2:12,3:78}[STAR]);UPB=np.array([0,np.cos(a_),-np.sin(a_)]);FWB=np.array([0,np.sin(a_),np.cos(a_)])
ch=[]
if STAR==2:ch.append(dict(bones=['drop'],tip=J['drop']+[0,-.2,0],k=[0],c=1.6,g=9.8,lim=[70]))
M=Bee(P,ch,{1:dict(hips=(0,-.02,0)),2:dict(hips=(0,-.03,0)),3:dict()}[STAR])
FPS=30
def hum(T,a=0,b=1,wide=18,soft=.06,rate=7.):      # beats a second, whole numbers of them in a loop
    N=round(rate*T)
    def f(u,v):v['hum']=np.array([u*N]);v['buzz']=v['buzz']+wide*(ss(u,a-soft,a+soft) if a>0 else 1)*(1-ss(u,b-soft,b+soft) if b<1 else 1)
    return f
def both(*F):
    def f(u,v):
        for g in F:g and g(u,v)
    return f
def alive(n=1,k=1):
    def f(u,v):w=S_(tau*u*n);v['hips'][1]+=.008*z*w*k;v['tail'][0]+=2.5*S_(tau*u*n-.8)*k;v['feel'][0]+=6*S_(tau*u*n*2+.5)*k;v['feel'][1]+=5*S_(tau*u*n+1.)*k;v['jaw'][0]+=.25*(1+S_(tau*u*n*2))*k;v['wf'][0]+=1.5*S_(tau*u*n-.4)*k
    return f
if STAR<3:
    up=dict(grip=(0,),tuck=(.75,))
    if STAR==1:OPEN=dict(wf=(20,-68,10),wb=(12,-46,8))      # folded wings swing out to the sides
    else:OPEN=dict(wf=(-22,-22,0),wb=(-6,-16,0))
    shut=dict(wf=(0,0,0),wb=(0,0,0))
    def groom(a,b):     # she wipes a feeler with a foreleg
        def f(u,v):w=ss(u,a,a+.05)*(1-ss(u,b-.05,b));q=S_((u-a)*70);v['fLf']=v['fLf']+w*np.array([-.22*z,(.02+.05*q)*z,(.58+.10*q)*z]);v['head']=v['head']+w*np.array([10,-8,14.]);v['feel'][0]-=w*(28+10*q)
        return f
    C['idle']=(6.,[(0,{}),(.14,dict(head=(2,-14,-3))),(.26,dict(head=(4,-12,-2),body=(1,-3,0))),(.36,dict(head=(0,4,0))),(.70,dict(head=(-4,14,5),tail=(-4,3,0))),(.80,dict(head=(2,12,3))),(1,{})],both(alive(3),groom(.38,.62),lambda u,v:(lambda w:(v.__setitem__('hum',np.array([u*42])),v['buzz'].__iadd__(w*7)))(ss(u,.66,.69)*(1-ss(u,.76,.79)))),True)
    def walk(u,v):
        sd,duty=.30*z*1.15,.56
        for k in FEET:
            ph=0. if k in ('Lf','Rm','Lb') else .5;t=(u+ph)%1
            if t<duty:q=t/duty;v['f'+k]=np.array([0,sd*(.5-q),0])
            else:q=(t-duty)/(1-duty);v['f'+k]=np.array([.02*z*S_(np.pi*q),sd*(-.5+ss(q,0,1)),.15*z*S_(np.pi*q)])
        a=S_(tau*u);v['hips']=np.array([.018*z*a,-.02*z+.016*z*np.cos(2*tau*u),0]);v['body']=np.array([2+1.5*S_(2*tau*u+.5),4*np.cos(tau*u),3.5*a]);v['head']=np.array([3+3*S_(2*tau*u),-5*np.cos(tau*u),-3*a]);v['tail']=np.array([3*S_(2*tau*u-1),-9*np.cos(tau*u-.6),-3*a]);v['feel']=np.array([8*S_(2*tau*u),7*S_(tau*u*2+1)]);v['wf'][0]+=2.5*S_(2*tau*u-.6);v['wb'][0]+=2*S_(2*tau*u-1)
    C['walk']=(.70,[(0,{})],walk,True)
    def sting(s):     # up, tail under, in with the sting
        return (1.1,[(0,{}),(.16,dict(hips=(0,-.16*z,-.06*z),body=(4,4*s,0),head=(8,0,0),grip=(1,),tuck=(0,),**OPEN)),(.24,dict(grip=(.6,),hips=(0,.02*z,-.06*z),**OPEN)),(.36,dict(hips=(.05*z*s,.46*z,-.10*z),body=(-34,8*s,6*s),head=(26,-6*s,0),tail=(42,0,0),**up,**OPEN)),(.46,dict(hips=(.02*z*s,.32*z,.30*z),body=(-58,2*s,2*s),head=(44,0,0),tail=(86,0,0),jaw=(1,),**up,**OPEN)),(.54,dict(hips=(.02*z*s,.33*z,.26*z),body=(-54,2*s,2*s),head=(40,0,0),tail=(80,0,0),jaw=(1,),**up,**OPEN)),(.72,dict(hips=(0,.26*z,.0),body=(-14,0,0),head=(10,0,0),tail=(10,0,0),grip=(0,),tuck=(.35,),**OPEN)),(.86,dict(hips=(0,-.08*z,0),body=(3,0,0),head=(4,0,0),grip=(1,),tuck=(0,),**OPEN)),(1,{})],hum(1.1,.17,.84,26),False)
    C['attack']=sting(1);C['attack2']=sting(-1)
    C['attack3']=(.95,[(0,{}),(.26,dict(hips=(0,-.05*z,-.17*z),body=(-6,0,0),head=(-16,0,0),jaw=(.2,),feel=(40,10))),(.34,dict(hips=(0,-.08*z,-.19*z),body=(-4,0,0),head=(-14,0,0),jaw=(2.4,),feel=(46,10),fLf=(.05*z,.10*z,.30*z),fRf=(.05*z,.10*z,.30*z))),(.46,dict(hips=(0,-.03*z,.26*z),body=(10,0,0),head=(12,0,0),jaw=(-.4,),tail=(-14,0,0),fLf=(-.10*z,.26*z,.16*z),fRf=(-.10*z,.26*z,.16*z))),(.53,dict(hips=(0,-.03*z,.24*z),head=(4,0,16),body=(9,0,0),jaw=(-.4,))),(.60,dict(hips=(0,-.03*z,.22*z),head=(4,0,-14),body=(8,0,0),fLf=(-.08*z,.22*z,.12*z),fRf=(-.08*z,.22*z,.12*z))),(1,{})],lambda u,v:(v.__setitem__('hum',np.array([u*9])),v['buzz'].__iadd__(9*ss(u,.3,.4)*(1-ss(u,.6,.75)))),False)
    C['attack4']=(1.1,[(0,{}),(.20,dict(hips=(0,-.12*z,0),body=(6,0,0),head=(10,0,0),**OPEN)),(.36,dict(hips=(0,.10*z,-.05*z),body=(-26,0,0),head=(14,0,0),fLf=(.12*z,.16*z,.60*z),fRf=(.12*z,.16*z,.60*z),jaw=(1.5,),**OPEN)),(.46,dict(hips=(0,-.10*z,.12*z),body=(12,0,0),head=(2,0,0),fLf=(.02*z,.18*z,0),fRf=(.02*z,.18*z,0),wf=((60,-60,0) if STAR==1 else (-62,-10,0)),wb=((40,-46,0) if STAR==1 else (-40,-10,0)),tail=(-10,0,0))),(.60,dict(hips=(0,-.08*z,.10*z),body=(10,0,0),fLf=(.02*z,.18*z,0),fRf=(.02*z,.18*z,0),**OPEN)),(1,{})],hum(1.1,.12,.44,20),False)
    def dance(a,b,k):     # the waggle dance, in the air
        def f(u,v):w=ss(u,a,a+.06)*(1-ss(u,b-.06,b));q=S_((u-a)*105);v['body']=v['body']+w*k*np.array([0,9*q,5*q]);v['tail']=v['tail']+w*k*np.array([0,24*S_((u-a)*105-.7),0]);v['head']=v['head']+w*k*np.array([0,-6*q,0])
        return f
    C['cast']=(1.7,[(0,{}),(.12,dict(hips=(0,-.16*z,-.02*z),body=(3,0,0),head=(8,0,0),**OPEN)),(.20,dict(grip=(.5,),**OPEN)),(.32,dict(hips=(0,.62*z,-.10*z),body=(-20,0,0),head=(14,0,0),tail=(6,0,0),jaw=(1,),**up,**OPEN)),(.50,dict(hips=(0,.70*z,-.14*z),body=(-24,0,0),head=(18,0,0),tail=(16,0,0),**up,**OPEN)),(.585,dict(hips=(0,.46*z,.32*z),body=(-60,0,0),head=(48,0,0),tail=(92,0,0),jaw=(2,),**up,**OPEN)),(.67,dict(hips=(0,.48*z,.28*z),body=(-56,0,0),head=(44,0,0),tail=(84,0,0),jaw=(2,),**up,**OPEN)),(.82,dict(hips=(0,.26*z,0),body=(-12,0,0),head=(8,0,0),tail=(8,0,0),grip=(0,),tuck=(.35,),**OPEN)),(.91,dict(hips=(0,-.09*z,0),body=(3,0,0),grip=(1,),tuck=(0,),**OPEN)),(1,{})],both(hum(1.7,.12,.90,28),dance(.30,.54,1.)),False)
    C['hit']=(.45,[(0,{}),(.25,dict(hips=(.03*z,-.07*z,-.10*z),body=(-8,-10,5),head=(-10,-14,8),feel=(-30,-10),wf=(14,-14,0),wb=(8,-8,0),tail=(12,8,0))),(1,{})],None,False)
    C['hit2']=(.5,[(0,{}),(.28,dict(hips=(-.03*z,-.13*z,-.03*z),body=(7,9,-7),head=(20,12,-8),feel=(-40,0),wf=(10,-10,0),tail=(-10,-9,0))),(1,{})],None,False)
    C['salute']=(2.2,[(0,{}),(.32,dict(hips=(0,-.12*z,.02*z),body=(12,0,0),head=(20,0,0),feel=(-36,14),fLf=(-.12*z,.02*z,.0),fRf=(-.12*z,.02*z,0),tail=(-12,0,0))),(.62,dict(hips=(0,-.12*z,.02*z),body=(12,0,0),head=(22,0,0),feel=(-30,14),fLf=(-.12*z,.02*z,.0),fRf=(-.12*z,.02*z,0),tail=(-12,0,0))),(1,{})],alive(2,.6),False)
    C['display']=(2.6,[(0,{}),(.14,dict(hips=(0,-.15*z,0),body=(3,0,0),head=(8,0,0),**OPEN)),(.30,dict(hips=(0,.50*z,0),body=(-30,0,0),head=(20,0,0),tail=(4,0,0),jaw=(1.4,),feel=(20,16),grip=(0,),tuck=(.1,),reach=(.4,),**OPEN)),(.70,dict(hips=(0,.56*z,.02*z),body=(-28,0,0),head=(18,0,0),tail=(10,0,0),jaw=(1.4,),feel=(16,16),grip=(0,),tuck=(.1,),reach=(.4,),**OPEN)),(.88,dict(hips=(0,-.09*z,0),body=(3,0,0),grip=(1,),tuck=(0,),**OPEN)),(1,{})],both(hum(2.6,.13,.87,28),lambda u,v:v['body'].__iadd__([0,16*S_(tau*ss(u,.3,.75)),0])),False)
    C['taunt']=(2.,[(0,{}),(.18,dict(head=(-6,0,12),feel=(26,0))),(.36,dict(head=(-6,0,-14),feel=(-10,8))),(.52,dict(head=(-8,0,12),hips=(0,.03*z,.04*z),tail=(18,0,0))),(1,{})],both(dance(.30,.85,.9),alive(2,.6),lambda u,v:(v.__setitem__('hum',np.array([u*14])),v['buzz'].__iadd__(8*ss(u,.3,.36)*(1-ss(u,.78,.86))))),False)
    C['watch']=(3.2,[(0,{}),(.18,dict(head=(-6,-26,-6),body=(0,-6,0),feel=(20,8))),(.42,dict(head=(-8,-28,-6),body=(0,-6,0))),(.62,dict(head=(-4,26,6),body=(0,6,0),feel=(14,8))),(.84,dict(head=(-6,28,6),body=(0,6,0))),(1,{})],alive(2),False)
    lie=dict(hips=(.02*z,-.02*z-(.24 if STAR==1 else .66),0),body=(4,14,164 if STAR==1 else 158),head=(-14,6,0),tail=(-6,0,0),grip=(0,),tuck=(1.,),jaw=(.6,),feel=(-30,0),wf=((26,-40,0) if STAR==1 else (-78,-6,0)),wb=((14,-24,0) if STAR==1 else (-50,-6,0)))
    lie['hips']=(.02*z,-J['hips'][1]+(.26 if STAR==1 else .40),0)
    C['death']=(1.9,[(0,{}),(.14,dict(hips=(0,.05*z,-.08*z),body=(-14,0,6),head=(-16,0,8),jaw=(2,),feel=(30,20),**OPEN)),(.30,dict(hips=(.02*z,.46*z,-.06*z),body=(-20,20,30),head=(-10,0,0),tail=(20,0,0),grip=(0,),tuck=(.2,),**OPEN)),(.44,dict(hips=(.04*z,.34*z,-.03*z),body=(-6,24,96),head=(-10,0,0),tail=(28,0,0),tuck=(.4,),grip=(0,),**OPEN)),(.58,{**lie,'tuck':(.25,)}),(.63,{**lie,'hips':(.02*z,lie['hips'][1]+.06*z,0),'tuck':(.35,)}),(.70,lie),(.76,{**lie,'tuck':(.75,)}),(.84,lie),(1,{**lie,'tuck':(1.1,)})],hum(1.9,.16,.46,24),False)
else:
    def hov(T,n=1,k=1.,rate=6.,wide=24,go=0.):     # hung on her wings; the swarm goes round once in `go` turns
        N=round(rate*T)
        def f(u,v):v['hum']=np.array([u*N]);v['buzz']=v['buzz']+wide;w=S_(tau*u*n);v['hips'][1]+=.045*w*k;v['tail']=v['tail']+k*np.array([4*S_(tau*u*n-.9),0,3*S_(tau*u-.5)]);v['tuck']=v['tuck']+.10*k*S_(tau*u*n-.6);v['feel']=v['feel']+k*np.array([6*S_(tau*u*n*2),4*S_(tau*u*n+1)]);v['jaw'][0]+=.2*(1+w)*k;v['orb']=v['orb']+go*u;v['body'][0]+=1.6*S_(tau*u*n+.6)*k
        return f
    C['idle']=(6.,[(0,{}),(.25,dict(head=(4,-12,2),body=(0,-6,2))),(.5,dict(head=(2,0,0))),(.75,dict(head=(4,13,-2),body=(0,6,-2))),(1,{})],hov(6.,3,1.,6.,22,1.),True)
    C['walk']=(1.2,[(0,dict(hips=(0,.02,0),body=(20,0,0),head=(-14,0,0),tail=(26,0,0),tuck=(.15,)))],both(hov(1.2,1,1.,7.5,26,0.),lambda u,v:(v['hips'].__iadd__([.05*S_(tau*u),0,0]),v['body'].__iadd__([0,0,5*S_(tau*u+.4)]),v['orb'].__iadd__([.03*S_(tau*u)]))),True)
    def sting(s):
        return (1.1,[(0,{}),(.28,dict(hips=(.05*s,.20,-.16),body=(-16,14*s,8*s),head=(10,-8*s,0),tail=(26,-10*s,0),tuck=(.5,),jaw=(1,))),(.36,dict(hips=(.05*s,.22,-.18),body=(-18,14*s,8*s),head=(12,-8*s,0),tail=(30,-10*s,0),tuck=(.6,))),(.46,dict(hips=(-.02*s,.08,.22),body=(-30,-6*s,-4*s),head=(24,4*s,0),tail=(-86,6*s,0),tuck=(.8,),jaw=(1.6,))),(.55,dict(hips=(-.02*s,.09,.20),body=(-28,-6*s,-4*s),head=(22,4*s,0),tail=(-80,6*s,0),tuck=(.8,))),(.78,dict(hips=(0,.02,.0),body=(4,0,0),tail=(12,0,0),tuck=(.1,))),(1,{})],hov(1.1,1,.4,7.5,26,0.),False)
    C['attack']=sting(1);C['attack2']=sting(-1)
    C['attack3']=(1.05,[(0,{}),(.32,dict(hips=(0,.12,-.14),body=(-14,0,0),head=(-6,0,0),wf=(38,0,10),wb=(24,0,8),tail=(14,0,0),tuck=(.4,),jaw=(1.5,))),(.46,dict(hips=(0,.02,.16),body=(18,0,0),head=(-10,0,0),wf=(-44,24,-14),wb=(-30,16,-10),tail=(30,0,0),reach=(.7,),jaw=(2.4,))),(.58,dict(hips=(0,.03,.12),body=(14,0,0),wf=(-34,18,-10),wb=(-24,12,-8),tail=(24,0,0),reach=(.6,))),(1,{})],hov(1.05,1,.4,7.,12,0.),False)
    C['attack4']=(1.1,[(0,{}),(.30,dict(hips=(0,.10,-.10),body=(-8,-20,0),head=(0,12,0),reach=(-.2,),tuck=(.4,))),(.46,dict(hips=(0,.04,.14),body=(12,16,0),head=(-4,-8,0),reach=(1.,),orb=(.34,),jaw=(2,),tail=(20,0,0))),(.60,dict(hips=(0,.04,.10),body=(9,10,0),reach=(.8,),orb=(.62,))),(.84,dict(orb=(.96,))),(1,dict(orb=(1.,)))],hov(1.1,1,.4,7.5,24,0.),False)
    C['cast']=(1.8,[(0,{}),(.20,dict(hips=(0,-.05,-.05),body=(10,0,0),head=(6,0,0),tuck=(.7,),tail=(-24,0,0),wf=(-20,8,0),wb=(-16,6,0),orb=(.12,))),(.44,dict(hips=(0,.34,-.12),body=(-16,0,0),head=(-4,0,0),reach=(.2,),wf=(24,-4,0),wb=(16,-4,0),tail=(16,0,0),jaw=(2,),orb=(.95,),rise=(.35,))),(.555,dict(hips=(0,.16,.22),body=(16,0,0),head=(-8,0,0),reach=(1.,),wf=(-26,16,0),wb=(-18,12,0),tail=(-50,0,0),jaw=(2.4,),orb=(1.45,),rise=(.1,))),(.66,dict(hips=(0,.16,.18),body=(13,0,0),head=(-6,0,0),reach=(.9,),tail=(-40,0,0),jaw=(2,),orb=(1.72,))),(.86,dict(orb=(1.97,),hips=(0,.02,0))),(1,dict(orb=(2.,)))],hov(1.8,1,.4,8.,28,0.),False)
    C['hit']=(.45,[(0,{}),(.25,dict(hips=(.03,-.04,-.12),body=(-12,-10,6),head=(-10,-10,6),tail=(24,8,0),feel=(-24,-8),wf=(12,-6,0),tuck=(.35,))),(1,{})],hov(.45,1,0.,6.7,22,0.),False)
    C['hit2']=(.5,[(0,{}),(.28,dict(hips=(-.04,-.09,-.05),body=(8,12,-10),head=(16,10,-8),tail=(-16,-10,0),feel=(-30,0),tuck=(.4,))),(1,{})],hov(.5,1,0.,6.,22,0.),False)
    C['salute']=(2.4,[(0,{}),(.34,dict(hips=(0,-.05,.02),body=(26,0,0),head=(14,0,0),tail=(30,0,0),tuck=(.6,),wf=(-14,10,0),wb=(-10,8,0),feel=(-24,8))),(.62,dict(hips=(0,-.05,.02),body=(26,0,0),head=(15,0,0),tail=(28,0,0),tuck=(.6,),wf=(-14,10,0),wb=(-10,8,0),feel=(-20,8))),(1,{})],hov(2.4,2,.6,6.,20,0.),False)
    C['display']=(3.,[(0,{}),(.18,dict(hips=(0,-.08,0),body=(10,0,0),head=(10,0,0),tuck=(.7,),wf=(-24,12,0),wb=(-20,8,0),orb=(.1,))),(.40,dict(hips=(0,.24,0),body=(-10,0,0),head=(-8,0,0),reach=(.35,),wf=(20,-6,0),wb=(12,-6,0),jaw=(1.6,),tail=(10,0,0),orb=(.9,),rise=(.3,))),(.72,dict(hips=(0,.24,0),body=(-10,0,0),head=(-8,0,0),reach=(.35,),wf=(20,-6,0),wb=(12,-6,0),orb=(1.8,),rise=(.3,))),(1,dict(orb=(2.,)))],hov(3.,2,.5,7.,22,0.),False)
    C['taunt']=(2.,[(0,{}),(.2,dict(head=(-6,0,12),body=(0,-8,0))),(.4,dict(head=(-6,0,-12),body=(0,8,0),reach=(.35,))),(.6,dict(head=(-8,0,10),jaw=(2,),tail=(-30,0,0),orb=(.5,))),(.85,dict(orb=(.95,))),(1,dict(orb=(1.,)))],hov(2.,2,.6,6.,22,0.),False)
    C['watch']=(3.4,[(0,{}),(.2,dict(head=(2,-24,4),body=(0,-14,3))),(.44,dict(head=(2,-26,4),body=(0,-14,3))),(.66,dict(head=(2,24,-4),body=(0,14,-3))),(.84,dict(head=(2,26,-4),body=(0,14,-3))),(1,{})],hov(3.4,2,1.,6.2,22,1.),False)
    lie=dict(hips=(.05,-1.55,-.12),body=(-74,14,10),head=(18,14,0),tail=(-22,0,0),tuck=(1.,),wf=(-26,20,20),wb=(-12,14,14),jaw=(1,),feel=(-34,0),orb=(1.5,),rise=(3.2,))
    C['death']=(2.1,[(0,{}),(.14,dict(hips=(0,.10,-.10),body=(-18,0,6),head=(-18,0,6),jaw=(2.4,),feel=(30,14),tail=(26,0,0),orb=(.12,),wf=(24,0,0),wb=(18,0,0))),(.36,dict(hips=(.03,-.30,-.06),body=(-8,40,22),head=(6,0,0),tail=(10,0,0),orb=(.5,),rise=(.6,),tuck=(.3,))),(.52,dict(hips=(.05,-1.0,-.08),body=(-44,60,18),head=(12,0,0),orb=(.85,),rise=(1.5,),tuck=(.4,),wf=(16,0,10),wb=(12,0,8))),(.66,{**lie,'body':(-74,14,10),'orb':(1.15,),'rise':(2.3,),'tuck':(.4,)}),(.71,{**lie,'hips':(.05,-1.49,-.12),'orb':(1.22,),'rise':(2.6,)}),(.78,{**lie,'orb':(1.32,),'rise':(2.9,)}),(1,lie)],lambda u,v:(v.__setitem__('hum',np.array([u*14])),v['buzz'].__iadd__(24*(1-ss(u,.44,.62)))),False)
run(tag,M,C,sys.argv[2].split(',') if len(sys.argv)>2 else None)
