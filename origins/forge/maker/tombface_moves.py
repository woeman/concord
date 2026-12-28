# How the Face over the Door moves: python tombface_moves.py STAR [clip,clip]. One and two stars have no legs: they walk as a man walks a
# heavy stone, tipped on one corner and swung round on it. Three stars has two legs of rock. The snakes never keep still.
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from move import *
import json
from scipy.spatial import ConvexHull
STAR=int(sys.argv[1]);tag=f't{STAR}';P=figure(tag);J=P.J;tau=2*np.pi;S_=np.sin;ss=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));C={}
SN=[dict(b=[f'sn_{i}_{j+1}' for j in range(sum(b.startswith(f'sn_{i}_') for b in P.B)-1)],i=i) for i in range(20) if f'sn_{i}_1' in J]
for s in SN:
    b=s['b'];s['seg']=[J[b[j+1]]-J[b[j]] for j in range(len(b)-1)]+[J[f"sn_{s['i']}_jaw"]-J[b[-1]]];s['side']=np.sign((J[b[-1]]-J['head'])[0]) or 1;s['out']=n_((J[b[-1]]-J['head'])*[1,1,.35]+[0,0,.25]);s['ph']=s['i']*2.39
def stands():      # the outside of all the rock that moves as one piece: what can touch the ground
    V=[]
    for p in json.load(open(tag+'.json'))['parts']:
        if p['key'].split('|')[1] in ('rock','front','face'):
            X=np.fromfile(p['file']+'.P','<f4').reshape(-1,3)
            if STAR==3:X=X[(X[:,1]>.98)]
            V.append(X)
    V=np.vstack(V).astype(float);return V[ConvexHull(V).vertices]
HULL=stands();BASE_Y=.0
class Stone(Mover):
    # turn (nod, swing, lean) of the whole stone, always resting on whichever edge is lowest; hop lifts it; head; doors 0 shut 1 wide; fR fL as in move.py (three stars)
    # snakes: sway how far they wander, wave counts it; strike (right, left) toward what is in front; flare outward; droop; bow back; snap opens their jaws
    BASE=dict(hips=(0,0,0),turn=(0,0,0),hop=(0,),head=(0,0,0),door=(0,),sway=(1,),wave=(0,),strike=(0,0),flare=(0,),droop=(0,),back=(0,),snap=(0,),aim=(0,0),fR=(.70,0,0,8,0),fL=(.70,0,0,8,0),grip=(1,),pivot=(1,))
    def __init__(s,P,stand={}):s.P=P;s.J=P.J;s.UP=P.UP;s.chains=[];s.stand={**s.BASE,**stand};s.kids=list(P.B)
    def solve(s,v):
        J=s.J;G={'root':np.eye(3)};X={'root':np.zeros(3)};at=lambda n:X[s.UP[n]]+G[s.UP[n]]@(J[n]-J[s.UP[n]])
        def put(n,R):X[n]=at(n);G[n]=R
        t=v['turn'];R=eu(t);H=J['hips'];G['hips']=R;q=(HULL-H)@R.T;low=q[:,1].min();h=v['hips'].copy()
        if STAR<3:
            tilt=eu((t[0],0,t[2]));yaw=eu((0,t[1],0));w=np.exp(-(q[:,1]-low)/.012);w/=w.sum();c=(HULL-H);sh=(w[:,None]*(c*[1,0,1]-(c@tilt.T)*[1,0,1])).sum(0);sh=sh*min(1,(abs(t[0])+abs(t[2]))/6)*float(v['pivot'][0]);X['hips']=H+h+yaw@sh;X['hips'][1]=max(H[1]+h[1],-low)+float(v['hop'][0])
        else:X['hips']=H+h;X['hips'][1]=max(X['hips'][1],-low)
        put('head',R@eu(v['head']))
        if STAR>1:
            for S,m in (('L',1),('R',-1)):put(f'door_{S}',R@eu((0,-112*float(v['door'][0])*m*-1,0)))
        if STAR==3:
            for S,m in (('R',-1),('L',1)):
                a,b,c=[J[f'leg_{S}_0{i}'] for i in (1,2,3)];f=v['f'+S];n1=f'leg_{S}_01';X[n1]=A=X['hips']+R@(a-H);to=np.array([f[0]*m,c[1]+f[2],c[2]+f[1]]);ride=X['hips']+R@(c-H);g=float(v['grip'][0]);to=to*g+ride*(1-g);u0,f0=b-a,c-b;la,lb=np.linalg.norm(u0),np.linalg.norm(f0);r=to-A;d=np.clip(np.linalg.norm(r),.35,(la+lb)*.999);n=n_(r);q=n_(R@np.array([m*.55,.0,1.]));q=n_(q-n*(q@n));x=(d*d+la*la-lb*lb)/(2*d);y=np.sqrt(max(0,la*la-x*x));e=n*x+q*y;W=n*d;n0=n_(c-a);q0=np.array([m*.55,0,1.]);q0=n_(q0-n0*(q0@n0));h0=np.cross(q0,n0);h1=np.cross(q,n)
                d0=n_(c-a)
                G[n1]=carry(u0,h0,e,h1);G[f'leg_{S}_02']=carry(f0,h0,W-e,h1);X[f'leg_{S}_02']=A+e;X[f'leg_{S}_03']=A+W;G[f'leg_{S}_03']=between(eu((f[4],(f[3]-8)*m,0)),R,1-g)
        hd=G['head'];sw=float(v['sway'][0]);wv=float(v['wave'][0]);fl,dr,bk=[float(v[k][0]) for k in ('flare','droop','back')]
        for z in SN:
            B=z['b'];n=len(B);k=float(v['strike'][0 if z['side']<0 else 1]);k=np.clip(k*1.18-.18*np.modf(z['i']*.618)[0],-.3,1);p=z['ph'];aim=np.array([-J[B[0]][0]*.55+float(v['aim'][0]),-.22+float(v['aim'][1]),1.]);out=z['out'];dn=n_(out*.60+hd.T@np.array([0,-1.,0])+np.array([0,0,.10])) if STAR>1 else n_(np.array([z['side']*.45,0,.35])+hd.T@np.array([0,-1.,0]))
            for j,b in enumerate(B):
                u=(j+1)/n;q=np.radians(sw*(4.+7.*u))*S_(tau*wv+p-j*1.05);q2=np.radians(sw*(3.+5.*u))*S_(tau*wv*2+p*1.7-j*.9)
                sg=n_(z['seg'][j]);M=np.eye(3)
                for tg,w in ((n_(aim),max(0,k)*(.35+.65*u)),(out,fl*.55*u),(dn,dr*(.35+.6*u)),(n_(np.array([out[0]*.6,.9,-.35])),bk*.50*u)):
                    if w>1e-3:M=part(least(M@sg,tg),min(1,w))@M
                M=Rt.from_rotvec([q2,q,.4*q]).as_matrix()@M;put(b,hd@M)
            f=n_(z['seg'][-1]);ax=n_(np.cross([0,1.,0],f));put(f"sn_{z['i']}_jaw",G[B[-1]]@Rt.from_rotvec(ax*np.radians(24*float(v['snap'][0])-5+3*S_(tau*wv*1+p))).as_matrix())
        for n in s.kids:
            if n not in G:put(n,G[s.UP[n]])
        return G,X
M=Stone(P,{} if STAR<3 else dict(hips=(0,-.05,0),fL=(.70,.05,0,8,0),fR=(.70,-.05,0,14,0)))
def live(n=1,k=1.,br=1):      # they wander all the time; the stone itself only just stirs
    def f(u,v):v['wave']=v['wave']+u*n;v['turn']=v['turn']+np.array([.5*S_(tau*u*br),.8*S_(tau*u),.35*S_(tau*u*br-1)])*k*(1 if STAR==3 else .55);v['head']=v['head']+np.array([.9*S_(tau*u*br-.8),0,.5*S_(tau*u)])*k
    return f
def one_(n=1):return lambda u,v:v.__setitem__('wave',v['wave']+u*n)
H2=STAR>1;R1={1:15,2:7.5,3:0}[STAR]
C['idle']=(5.6,[(0,{}),(.30,dict(head=(2,-9,1))),(.48,dict(head=(3,-8,1))),(.72,dict(head=(0,9,-1))),(1,{})],live(2,1.,2),True)
if STAR<3:
    def walk(u,v):      # tip on the left corner, swing the right one forward; tip on the right, swing the left
        a=S_(tau*u);y=-np.cos(tau*u);v['turn']=np.array([3.+1.2*np.cos(2*tau*u),(17 if STAR==1 else 13)*y,R1*np.sign(a)*abs(a)**.8]);v['head']=np.array([0,-6*y,-2.5*a]);v['wave']=v['wave']+u;v['sway']=v['sway']*1.35;v['hop']=np.array([.012*abs(S_(tau*u))]);v['door']=np.array([.07*max(0,S_(2*tau*u+.6))])
    C['walk']=({1:1.15,2:1.35}[STAR],[(0,{})],walk,True)
else:
    def walk(u,v):
        sd,duty=.56,.62
        for q,ph in (('L',0.),('R',.5)):
            t=(u+ph)%1
            if t<duty:k=t/duty;v['f'+q]=np.array([.66,sd*(.5-k),0,8,16*ss(k,.78,1.)])
            else:k=(t-duty)/(1-duty);v['f'+q]=np.array([.66+.05*S_(np.pi*k),sd*(-.5+ss(k,0,1)),.17*S_(np.pi*k)**1.1,8,16*(1-k)**1.5-9*S_(np.pi*k)*k])
        a=np.cos(tau*u);r_=np.cos(tau*(u-.31));v['hips']=np.array([.10*r_,-.105+.030*np.cos(2*tau*(u-.06)),0]);v['turn']=np.array([4+1.2*S_(2*tau*u),-9*a,5.5*r_]);v['head']=np.array([1,6*a,-3*r_]);v['wave']=v['wave']+u;v['sway']=v['sway']*1.3;v['door']=np.array([.05*max(0,S_(2*tau*u))])
    C['walk']=(1.7,[(0,{})],walk,True)
def lash(sd):      # the snakes of one side draw back and strike together; he leans in behind them
    k=lambda q:(q,0) if sd<0 else (0,q)
    a=dict(turn=(-4 if STAR<3 else -5,14*sd*-1,0),head=(-3,10*sd*-1,0),back=(.8,),snap=(.5,));b=dict(turn=(9 if STAR==1 else 6,-13*sd*-1,2*sd),head=(5,-7*sd*-1,0),back=(0,),strike=k(1.),snap=(1.,))
    if STAR==3:a['hips']=(0,-.06,-.10);b['hips']=(0,-.14,.13)
    return (1.1,[(0,{}),(.30,a),(.37,{**a,'back':(1.,)}),(.46,b),(.56,{**b,'snap':(.1,)}),(1,{})],one_(1),False)
C['attack']=lash(-1);C['attack2']=lash(1)
if STAR<3:      # he rocks back and brings the whole stone down
    w=20 if STAR==1 else 12;C['attack3']=(1.15,[(0,{}),(.30,dict(turn=(-w,0,0),head=(-4,0,0),flare=(.6,),sway=(.6,))),(.36,dict(turn=(-w*1.05,0,0),flare=(.8,),snap=(.6,))),(.46,dict(turn=(w*1.15,0,0),head=(7,0,0),flare=(0,),strike=(.75,.75),snap=(1,))),(.56,dict(turn=(w*.95,0,0),head=(4,0,0),strike=(.6,.6),snap=(.2,))),(.78,dict(turn=(-2.5,0,0))),(.88,dict(turn=(1,0,0))),(1,{})],one_(1),False)
else:      # a foot like a fallen pillar
    C['attack3']=(1.15,[(0,{}),(.30,dict(hips=(-.17,-.03,-.05),turn=(-5,5,9),head=(4,0,-3),fL=(.66,.30,.40,8,-14),flare=(.6,))),(.37,dict(hips=(-.17,-.02,-.04),turn=(-5,5,10),fL=(.66,.34,.44,8,-16),flare=(.7,),snap=(.6,))),(.46,dict(hips=(.10,-.17,.14),turn=(9,-4,-4),head=(6,0,0),fL=(.68,.36,0,8,0),flare=(0,),strike=(.5,.5),snap=(1,))),(.60,dict(hips=(.09,-.15,.12),turn=(7,-4,-3),fL=(.68,.36,0,8,0),strike=(.3,.3),snap=(.2,))),(.80,dict(fL=(.69,.20,.05,8,4))),(1,{})],one_(1),False)
C['attack4']=(1.1,[(0,{}),(.30,dict(turn=(-6,0,0),head=(-5,0,0),back=(.9,),snap=(.5,),**({'hips':(0,-.05,-.10)} if STAR==3 else {}))),(.37,dict(back=(1.,))),(.46,dict(turn=(8,0,0),head=(6,0,0),back=(0,),strike=(1,1),snap=(1,),aim=(0,.02),**({'hips':(0,-.15,.14)} if STAR==3 else {}))),(.57,dict(turn=(7,0,0),head=(5,0,0),strike=(.95,.95),snap=(.1,),**({'hips':(0,-.14,.13)} if STAR==3 else {}))),(1,{})],one_(1),False)
def quake(a,b_,k):
    def f(u,v):w=ss(u,a,a+.05)*(1-ss(u,b_,b_+.08));v['turn']=v['turn']+np.array([.8*S_(u*150),0,.7*S_(u*123)])*k*w;v['wave']=v['wave']+u*2
    return f
C['cast']=(1.8,[(0,{}),(.18,dict(turn=(6,0,0),head=(9,0,0),droop=(.35,),door=(0,),sway=(.4,))),(.40,dict(turn=(-7,0,0),head=(-7,0,0),flare=(1.,),droop=(0,),snap=(.5,),door=(.12,),sway=(1.3,),**({'hips':(0,-.02,-.06)} if STAR==3 else {}))),(.50,dict(turn=(-7,0,0),head=(-6,0,0),flare=(1.,),door=(.25,),snap=(.7,))),(.56,dict(turn=(6,0,0),head=(5,0,0),flare=(.9,),door=(1.,),snap=(1.,),**({'hips':(0,-.13,.08)} if STAR==3 else {}))),(.76,dict(turn=(5,0,0),head=(4,0,0),flare=(.8,),door=(.95,),snap=(.5,),**({'hips':(0,-.12,.07)} if STAR==3 else {}))),(.90,dict(door=(0,))),(1,{})],quake(.42,.72,1.),False)
C['hit']=(.5,[(0,{}),(.24,dict(turn=(-8,-9,4),head=(-6,-8,3),back=(.6,),snap=(1,),**({'hips':(.02,-.08,-.10)} if STAR==3 else {}))),(.6,dict(turn=(2,2,-1))),(1,{})],one_(1),False)
C['hit2']=(.55,[(0,{}),(.26,dict(turn=(5,10,-7 if STAR<3 else -5),head=(7,8,-4),droop=(.4,),snap=(.7,),**({'hips':(-.05,-.10,0)} if STAR==3 else {}))),(.62,dict(turn=(-1.5,-2,1.5))),(1,{})],one_(1),False)
C['salute']=(2.4,[(0,{}),(.34,dict(turn=(12 if STAR<3 else 10,0,0),head=(12,0,0),droop=(.55,),sway=(.4,),**({'hips':(0,-.16,-.04)} if STAR==3 else {}))),(.62,dict(turn=(12 if STAR<3 else 10,0,0),head=(13,0,0),droop=(.6,),sway=(.4,),**({'hips':(0,-.16,-.04)} if STAR==3 else {}))),(1,{})],one_(1),False)
C['display']=(2.8,[(0,{}),(.16,dict(turn=(5,0,0),head=(8,0,0),droop=(.4,))),(.36,dict(turn=(-6,0,0),head=(-8,0,0),droop=(0,),flare=(1.,),snap=(1.,),door=(.9,),sway=(1.5,),**({'hips':(0,.0,-.03)} if STAR==3 else {}))),(.66,dict(turn=(-5,3,0),head=(-7,4,0),flare=(.95,),snap=(.8,),door=(1.,),sway=(1.5,))),(.84,dict(door=(0,),snap=(0,))),(1,{})],quake(.36,.64,.8),False)
C['taunt']=(2.,[(0,{}),(.20,dict(turn=(-3,-8,3),head=(-5,-6,3),door=(.45,),snap=(1,))),(.32,dict(door=(0,),snap=(0,))),(.44,dict(turn=(-3,7,-3),head=(-5,6,-3),door=(.45,),snap=(1,))),(.56,dict(door=(0,),snap=(0,))),(.68,dict(turn=(-3,-4,1),head=(-4,0,0),door=(.55,),snap=(1,))),(.80,dict(door=(0,),snap=(0,))),(1,{})],one_(2),False)
C['watch']=(3.4,[(0,{}),(.2,dict(turn=(0,-9,0),head=(2,-14,2))),(.42,dict(turn=(0,-9,0),head=(1,-15,2))),(.64,dict(turn=(0,9,0),head=(2,14,-2))),(.84,dict(turn=(0,9,0),head=(1,15,-2))),(1,{})],live(1,.6,1),False)
if STAR<3:
    e=-88 if STAR==2 else -74;C['death']=(2.,[(0,{}),(.12,dict(turn=(7,6,5),head=(8,0,3),flare=(.7,),snap=(1,))),(.24,dict(turn=(-6,-5,-7),head=(-4,0,-3),door=(.5,),flare=(.4,))),(.36,dict(turn=(-16,-2,3),droop=(.1,),door=(.8,),flare=(0,))),(.56,dict(turn=(e,0,0),head=(-6,0,0),door=(1.,),droop=(.45,),snap=(1,),pivot=(1,))),(.63,dict(turn=(e+6,0,1.5),head=(3,0,0),door=(.7,))),(.70,dict(turn=(e,0,-1),head=(0,0,0),door=(.95,),droop=(.8,),sway=(.3,))),(.85,dict(droop=(.95,),snap=(.4,),sway=(.05,))),(1,dict(turn=(e,0,0),head=(2,4,0),door=(.9,),droop=(1.,),snap=(.4,),sway=(0,)))],one_(1),False)
else:
    C['death']=(2.2,[(0,{}),(.12,dict(hips=(0,-.05,.05),turn=(7,5,4),head=(9,0,3),flare=(.8,),snap=(1,))),(.26,dict(hips=(.03,-.18,-.02),turn=(-5,-4,-6),head=(-4,0,-3),door=(.6,),flare=(.4,))),(.42,dict(hips=(0,-.56,-.10),turn=(-10,0,3),door=(.9,),flare=(0,),fL=(.98,.18,0,20,-8),fR=(.98,.10,0,24,-8),grip=(1,))),(.62,dict(hips=(0,-1.0,-.35),turn=(-86,0,0),head=(-5,0,0),door=(1.,),droop=(.4,),snap=(1,),fL=(.98,.42,.10,20,-60),fR=(.98,.36,.10,24,-60),grip=(.9,))),(.69,dict(hips=(0,-1.0,-.35),turn=(-80,0,1),head=(3,0,0),door=(.75,))),(.76,dict(turn=(-86,0,0),door=(.95,),droop=(.8,),sway=(.3,))),(1,dict(hips=(0,-1.0,-.35),turn=(-86,0,0),head=(2,4,0),door=(.9,),droop=(1.,),snap=(.4,),sway=(0,),fL=(.98,.46,.06,20,-70),fR=(.98,.42,.06,24,-70),grip=(.9,)))],one_(1),False)
run(tag,M,C,sys.argv[2].split(',') if len(sys.argv)>2 else None)
