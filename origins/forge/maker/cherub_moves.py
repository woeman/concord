# How the Throne Sphinx moves: python cherub_moves.py STAR [clip,clip]
#   One star and three sit, and never get up: they lift on their wings and glide. Two stars walks. At three the pair are mirrors of each other, a breath apart, and carry the seat between them.
#   wing (raise, sweep, bend)   raise above 0 leans the wings in, below 0 lets them down to the sides; sweep below 0 turns their faces forward
import sys,os,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from prowl import *
STAR=int(sys.argv[1]);tag=f'c{STAR}';S_=np.sin;tau=2*np.pi;ease=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));K=dict
def wings(s,v,G,put,C):
    for S,m in (('R',-1),('L',1)):
        ra,sw_,bd=v['wing'];w=lambda a_,b_:Rt.from_euler('YZ',[b_*m,a_*m],degrees=True).as_matrix();put(f'wing_{S}_1',C@w(ra,sw_));put(f'wing_{S}_2',G[f'wing_{S}_1']@w(bd,sw_*.18));put(f'wing_{S}_3',G[f'wing_{S}_2']@w(bd*1.3,sw_*.18))
class Seat(Mover):      # seated: hips on the floor, haunches fast to them, two forelegs that reach
    BASE=dict(hips=(0,0,0),turn=(0,0,0),spine=(0,0,0),head=(0,0,0),FR=(0,0,0,0),FL=(0,0,0,0),grip=(1,),wing=(0,0,0),tail=(0,0))
    def __init__(s,P):s.P=P;s.J=P.J;s.UP=P.UP;s.chains=[];s.stand=dict(s.BASE);s.kids=P.B
    def solve(s,v):
        J=s.J;G={'root':np.eye(3)};X={'root':np.zeros(3)};at=lambda n:X[s.UP[n]]+G[s.UP[n]]@(J[n]-J[s.UP[n]])
        def put(n,R):X[n]=at(n);G[n]=R
        H=eu(v['turn']);G['hips']=H;X['hips']=J['hips']+v['hips'];sp=eu(v['spine']);put('spine',H@part(sp,.5));put('chest',H@sp);C=G['chest'];hd=eu(v['head']);put('neck',between(C,hd,.5));put('head',hd);k=float(v['grip'][0])
        for S,m in (('R',-1),('L',1)):
            a,b,c=[J[f'fore_{S}_{i}'] for i in (1,2,3)];f=v['F'+S];o=np.array([f[0]*m,f[2],f[1]]);T=(c+o)*k+(X['chest']+C@(c-J['chest'])+C@o)*(1-k);A=X['chest']+C@(a-J['chest']);u0,f0=b-a,c-b;la,lb=np.linalg.norm(u0),np.linalg.norm(f0);W=T-A;l=np.linalg.norm(W);r=np.clip(l,abs(la-lb)+.03,(la+lb)*.998);n=n_(W);n0=n_(c-a);q0=n_(np.array([0,0,-1.])-n0*(np.array([0,0,-1.])@n0));q=C@q0;q=n_(q-n*(q@n));x=(r*r+la*la-lb*lb)/(2*r);y=np.sqrt(max(0,la*la-x*x));e=n*x+q*y
            G[f'fore_{S}_1']=carry(u0,np.cross(q0,n0),e,np.cross(q,n));G[f'fore_{S}_2']=carry(f0,np.cross(q0,n0),n*r-e,np.cross(q,n));X[f'fore_{S}_1']=A;X[f'fore_{S}_2']=A+e;X[f'fore_{S}_3']=A+n*r;G[f'fore_{S}_3']=between(C,np.eye(3),k)@rx(f[3])
        wings(s,v,G,put,C);a,b=v['tail']
        for i in range(1,6):put(f'tail_{i}',G[s.UP[f'tail_{i}']]@Rt.from_rotvec(np.radians([a*.4,b*.4,0])).as_matrix())
        for n in s.kids:
            if n not in G:put(n,G[s.UP[n]])
        return G,X
BEAT=lambda n,a,ph=0.:lambda u,v:v.__setitem__('wing',v['wing']+np.array([-a*(.5+.5*S_(tau*(u*n+ph))),-a*.35*S_(tau*(u*n+ph)+.9),-a*.35*S_(tau*(u*n+ph)-1.)]))
def both(*f):
    def g(u,v):[h(u,v) for h in f if h]
    return g
def breathe(n=2,w=3.):
    def f(u,v):q=S_(tau*u*n);v['spine']=v['spine']+[-1.0*q,0,0];v['head']=v['head']+[.5*q,0,0];v['wing']=v['wing']+[-w*(.5-.5*np.cos(tau*u*n)),-w*.7*S_(tau*u*n),-w*.4*S_(tau*u*n-.8)]
    return f
UPW=(6,8,4);WIDE=(-34,-42,-10);FRONT=(-8,-78,-14);DOWN=(-72,-20,-16)
def seated():
    C={};T_=(0,.13,0)
    C['idle']=(5.2,[(0,{}),(.2,K(head=(1,-14,0))),(.42,K(head=(0,-15,0))),(.6,K(head=(1,11,0))),(.82,K(head=(0,12,0))),(1,{})],breathe(2,4),True)
    def glide(u,v):q=S_(tau*u);v['hips']=np.array([0,.17+.045*S_(tau*u-1.2),0]);v['turn']=np.array([9,0,1.2*q]);v['spine']=np.array([2,0,0]);v['head']=np.array([3+1.5*q,0,0]);v['grip']=np.array([0]);v['FR']=np.array([0,-.10,.10,22+4*q]);v['FL']=np.array([0,-.13,.12,26-4*q]);v['tail']=np.array([10+6*S_(tau*u-1.),-6]);v['wing']=np.array([-26-30*q,-22-14*np.cos(tau*u),-10+16*np.cos(tau*u)])
    C['walk']=(.95,[(0,{}),(1,{})],glide,True)
    # he does not strike: he opens his wings at them, and the light goes out from between
    C['attack']=(1.0,[(0,{}),(.24,K(turn=(-4,0,0),spine=(-5,0,0),head=(-3,0,0),wing=WIDE,FR=(0,.05,.16,24))),(.40,K(turn=(3,0,0),spine=(6,0,0),head=(5,0,0),wing=FRONT,FR=(0,.10,0,0))),(.58,K(spine=(4,0,0),head=(4,0,0),wing=(-6,-66,-10),FR=(0,.10,0,0))),(.82,K(wing=(-2,-14,-2),FR=(0,.03,.03,8))),(1,{})],None,False)
    C['attack2']=(1.0,[(0,{}),(.24,K(hips=(.015,0,0),turn=(-4,-5,3),spine=(-5,-7,4),head=(-3,-6,0),wing=(4,14,6),FL=(.03,.14,.42,-24))),(.42,K(hips=(-.01,0,0),turn=(3,3,-1),spine=(7,5,-2),head=(6,3,0),wing=(-12,-46,-8),FL=(0,.12,.0,0))),(.58,K(turn=(2,2,0),spine=(5,3,0),head=(5,2,0),wing=(-10,-38,-6),FL=(0,.12,0,0))),(.82,K(FL=(0,.05,.03,8),wing=(0,-8,0))),(1,{})],None,False)
    C['attack3']=(1.05,[(0,{}),(.24,K(turn=(-6,0,0),spine=(-7,0,0),head=(-16,0,0),wing=(5,18,6))),(.44,K(turn=(4,0,0),spine=(9,0,0),head=(26,0,0),wing=(-20,-56,-12))),(.60,K(turn=(3,0,0),spine=(7,0,0),head=(20,0,0),wing=(-16,-46,-10))),(.84,K(head=(3,0,0),wing=(0,-8,0))),(1,{})],None,False)
    C['attack4']=(1.3,[(0,{}),(.20,K(hips=(0,0,0),spine=(4,0,0),head=(6,0,0),wing=(9,22,8))),(.40,K(hips=(0,.20,-.03),turn=(-12,0,0),spine=(-6,0,0),head=(-8,0,0),wing=(-30,-30,-10),grip=(0,),FR=(.05,.14,.26,-10),FL=(.05,.14,.26,-10),tail=(8,0))),(.48,K(hips=(0,.19,-.02),turn=(-10,0,0),spine=(-6,0,0),head=(-6,0,0),wing=(-36,-20,-6),grip=(0,),FR=(.05,.14,.28,-10),FL=(.05,.14,.28,-10),tail=(8,0))),(.565,K(hips=(0,0,.0),turn=(4,0,0),spine=(9,0,0),head=(12,0,0),wing=(-14,-80,-14),grip=(1,),FR=(0,.10,0,0),FL=(0,.10,0,0))),(.70,K(spine=(6,0,0),head=(8,0,0),wing=(-12,-66,-10),FR=(0,.10,0,0),FL=(0,.10,0,0))),(.88,K(wing=(0,-10,0),FR=(0,.03,.02,6),FL=(0,.05,0,0))),(1,{})],None,False)
    # Beside the Throne: the wings go up, come over whoever is in most danger, and stay there
    C['cast']=(1.7,[(0,{}),(.20,K(spine=(3,0,0),head=(12,0,0),wing=(8,16,8))),(.42,K(hips=(0,.13,0),turn=(-5,0,0),spine=(-7,0,0),head=(-10,0,0),wing=(-40,-34,-16),grip=(.15,),FR=(.02,.0,.06,10),FL=(.02,.0,.06,10),tail=(6,0))),(.53,K(hips=(0,.05,0),turn=(1,0,0),spine=(3,0,0),head=(3,0,0),wing=(-10,-84,-18),grip=(.6,))),(.62,K(hips=(0,0,0),spine=(4,0,0),head=(5,0,0),wing=(-6,-88,-20),grip=(1,))),(.80,K(spine=(3,0,0),head=(4,0,0),wing=(-7,-82,-18))),(1,{})],None,False)
    C['hit']=(.5,[(0,{}),(.24,K(turn=(-5,-4,4),spine=(-6,-8,4),head=(-10,-16,6),wing=(-16,16,-6))),(.55,K(turn=(-1,0,1),head=(2,-4,1),wing=(-4,2,0))),(1,{})],None,False)
    C['hit2']=(.55,[(0,{}),(.28,K(turn=(4,4,-4),spine=(8,8,-4),head=(18,12,-6),wing=(-20,-20,-8))),(.55,K(turn=(1,1,-1),head=(6,3,-1),wing=(-6,-6,0))),(1,{})],None,False)
    C['salute']=(2.4,[(0,{}),(.28,K(turn=(3,0,0),spine=(9,0,0),head=(28,0,0),wing=(-20,-60,-10))),(.62,K(turn=(3,0,0),spine=(9,0,0),head=(30,0,0),wing=(-22,-64,-10))),(.84,K(head=(4,0,0),wing=(-4,-10,0))),(1,{})],None,False)
    C['display']=(3.0,[(0,{}),(.22,K(spine=(-4,0,0),head=(-8,0,0),wing=(-52,-50,-16))),(.45,K(spine=(-4,0,0),head=(-9,-10,0),wing=(-56,-54,-18))),(.68,K(spine=(-4,0,0),head=(-9,10,0),wing=(-52,-50,-16))),(.86,K(wing=(6,8,4))),(1,{})],breathe(2,3),False)
    C['taunt']=(2.0,[(0,{}),(.18,K(hips=(0,.10,0),turn=(-6,0,0),grip=(0,),wing=(-44,-20,-10),FR=(0,.03,.08,0),FL=(0,.03,.08,0))),(.30,K(hips=(0,0,0),turn=(2,0,0),spine=(4,0,0),head=(4,0,0),grip=(1,),wing=(-10,-60,-10))),(.50,K(head=(-6,-12,0),wing=(-30,-52,-10))),(.72,K(head=(-6,12,0),wing=(-30,-52,-10))),(.88,K(wing=(0,-8,0))),(1,{})],None,False)
    C['watch']=(3.6,[(0,{}),(.2,K(spine=(0,-6,0),head=(2,-42,0),wing=(0,4,0))),(.42,K(spine=(0,-6,0),head=(0,-46,0))),(.62,K(spine=(0,6,0),head=(2,42,0))),(.82,K(spine=(0,6,0),head=(0,46,0))),(1,{})],breathe(2,3),False)
    LAID=dict(hips=(0,-.02,.06),turn=(17,0,0),spine=(40,0,3),head=(52,-10,8),wing=DOWN,FR=(.06,.46,-.02,-16),FL=(.05,.42,-.02,-16))
    C['death']=(2.0,[(0,{}),(.14,K(turn=(-7,0,2),spine=(-8,0,2),head=(-20,8,5),wing=(-30,-50,-8),FR=(0,0,.10,14))),(.32,K(turn=(2,0,-1),spine=(6,0,-1),head=(10,2,2),wing=(-26,-20,-8),FR=(.02,.10,0,0),FL=(.02,.06,0,0))),(.56,K(hips=(0,0,.03),turn=(11,0,0),spine=(27,0,2),head=(34,-6,6),wing=(-48,-24,-12),FR=(.05,.36,.0,-10),FL=(.04,.32,.0,-10))),(.68,K(**LAID)),(.74,K(**{**LAID,'head':(46,-10,8),'wing':(-66,-20,-14)})),(1,K(**LAID))],None,False)
    return C
def standing(Mv):
    C={};PW=('FR','FL','HR','HL')
    C['idle']=(5.2,[(0,{}),(.2,K(head=(1,-14,0),hips=(-.008,0,0))),(.42,K(head=(0,-15,0),hips=(-.008,0,0))),(.6,K(head=(1,11,0),hips=(.008,0,0))),(.82,K(head=(0,12,0))),(1,{})],both(breathe(2,4),lambda u,v:v.__setitem__('hips',v['hips']+[0,-.004*(1+S_(tau*2*u)),0])),True)
    def walk(u,v):
        duty=.64;st=.42
        for L,ph in (('HL',0),('FL',.25),('HR',.5),('FR',.75)):
            x=(u-ph)%1;y=np.zeros(4)
            if x<duty:q=x/duty;y[1]=st*(.5-q);y[3]=10*ease(q,.7,1)
            else:q=(x-duty)/(1-duty);e=q*q*(3-2*q);y[1]=st*(e-.5);y[2]=(.15 if L[0]=='F' else .09)*np.sin(np.pi*q)**1.2;y[3]=(44 if L[0]=='F' else 26)*np.sin(np.pi*min(1,q*1.12))*(1-q)
            y[0]=-.035;v[L]=y
        v['hips']=np.array([.010*S_(tau*(u+.05)),-.022+.010*np.cos(2*tau*u),0]);v['turn']=np.array([1.*S_(2*tau*u),3.5*S_(tau*(u-.1)),2.2*S_(tau*(u+.02))]);v['spine']=np.array([1.2*S_(2*tau*u+1.),-6*S_(tau*(u-.1)),-3*S_(tau*(u+.02))]);v['head']=np.array([1.5+1.2*S_(2*tau*u+.6),-1.*S_(tau*u),0]);v['wing']=np.array([-3-3*S_(2*tau*u),-4*S_(2*tau*u+.8),-2*S_(2*tau*u-.6)]);v['tail']=np.array([4*S_(2*tau*u),14*S_(tau*u)])
    C['walk']=(1.0,[(0,{}),(1,{})],walk,True)
    C['attack']=(1.0,[(0,{}),(.24,K(hips=(0,-.05,-.08),turn=(-3,0,0),spine=(-5,0,0),head=(-3,0,0),wing=WIDE)),(.40,K(hips=(0,-.03,.09),turn=(2,0,0),spine=(6,0,0),head=(6,0,0),wing=FRONT)),(.58,K(hips=(0,-.02,.07),spine=(4,0,0),head=(4,0,0),wing=(-6,-66,-10))),(.82,K(wing=(-2,-14,-2))),(1,{})],None,False)
    C['attack2']=(1.0,[(0,{}),(.24,K(hips=(-.02,-.03,-.07),turn=(-5,-4,2),spine=(-7,-8,3),head=(-3,-6,0),wing=(4,14,6),FL=(.02,.16,.52,-10))),(.42,K(hips=(.0,-.05,.10),turn=(3,3,0),spine=(8,5,0),head=(8,3,0),wing=(-12,-46,-8),FL=(0,.26,.0,0))),(.58,K(hips=(0,-.04,.08),turn=(2,2,0),spine=(5,3,0),head=(5,2,0),wing=(-10,-38,-6),FL=(0,.26,0,0))),(.82,K(FL=(0,.10,.05,12),wing=(0,-8,0))),(1,{})],None,False)
    C['attack3']=(1.05,[(0,{}),(.24,K(hips=(0,-.05,-.10),turn=(-4,0,0),spine=(-5,0,0),head=(-16,0,0),wing=(5,18,6))),(.44,K(hips=(0,-.06,.13),turn=(3,0,0),spine=(9,0,0),head=(28,0,0),wing=(-20,-56,-12),FR=(0,.14,0,0))),(.60,K(hips=(0,-.05,.10),turn=(2,0,0),spine=(7,0,0),head=(20,0,0),wing=(-16,-46,-10),FR=(0,.14,0,0))),(.84,K(head=(3,0,0),wing=(0,-8,0),FR=(0,.06,.04,10))),(1,{})],None,False)
    C['attack4']=(1.3,[(0,{}),(.20,K(hips=(0,-.12,-.10),turn=(2,0,0),spine=(3,0,0),head=(5,0,0),wing=(9,22,8))),(.40,K(hips=(0,.06,-.04),turn=(-30,0,0),spine=(-10,0,0),head=(-10,0,0),wing=(-30,-30,-10),FR=(.04,.20,.72,34),FL=(.04,.12,.64,40))),(.48,K(hips=(0,.07,-.02),turn=(-29,0,0),spine=(-10,0,0),head=(-8,0,0),wing=(-36,-20,-6),FR=(.04,.24,.74,26),FL=(.04,.16,.66,32))),(.565,K(hips=(0,-.08,.10),turn=(4,0,0),spine=(9,0,0),head=(14,0,0),wing=(-14,-80,-14),FR=(0,.24,0,0),FL=(0,.20,0,0))),(.70,K(hips=(0,-.07,.08),turn=(3,0,0),spine=(6,0,0),head=(8,0,0),wing=(-12,-66,-10),FR=(0,.24,0,0),FL=(0,.20,0,0))),(.88,K(wing=(0,-10,0),FR=(0,.10,.05,12),FL=(0,.06,0,0))),(1,{})],None,False)
    C['cast']=(1.7,[(0,{}),(.20,K(hips=(0,-.08,-.03),spine=(3,0,0),head=(14,0,0),wing=(8,16,8))),(.42,K(hips=(0,.03,-.04),turn=(-7,0,0),spine=(-7,0,0),head=(-12,0,0),wing=(-40,-34,-16),FR=(0,.05,.10,18))),(.53,K(hips=(0,-.05,.06),turn=(2,0,0),spine=(4,0,0),head=(4,0,0),wing=(-10,-84,-18),FR=(0,.14,0,0))),(.62,K(hips=(0,-.05,.06),turn=(2,0,0),spine=(4,0,0),head=(6,0,0),wing=(-6,-88,-20),FR=(0,.14,0,0))),(.80,K(hips=(0,-.04,.04),spine=(3,0,0),head=(5,0,0),wing=(-7,-82,-18),FR=(0,.12,0,0))),(1,{})],None,False)
    C['hit']=(.5,[(0,{}),(.24,K(hips=(.02,-.05,-.08),turn=(-2,-4,3),spine=(-3,-9,4),head=(-8,-18,8),wing=(-16,16,-6))),(.55,K(hips=(.01,-.02,-.02),head=(2,-5,2),wing=(-4,2,0))),(1,{})],None,False)
    C['hit2']=(.55,[(0,{}),(.28,K(hips=(-.02,-.09,-.05),turn=(3,4,-4),spine=(6,8,-4),head=(18,13,-6),wing=(-20,-20,-8))),(.55,K(hips=(0,-.03,-.01),head=(7,4,-2),wing=(-6,-6,0))),(1,{})],None,False)
    C['salute']=(2.4,[(0,{}),(.30,K(hips=(0,-.04,-.10),turn=(13,0,0),spine=(8,0,0),head=(30,0,0),wing=(-20,-60,-10),FR=(0,.30,0,0),FL=(0,-.06,0,30))),(.62,K(hips=(0,-.04,-.10),turn=(13,0,0),spine=(8,0,0),head=(32,0,0),wing=(-22,-64,-10),FR=(0,.30,0,0),FL=(0,-.06,0,30))),(.84,K(head=(4,0,0),wing=(-4,-10,0),FR=(0,.12,.05,12))),(1,{})],None,False)
    C['display']=(3.0,[(0,{}),(.22,K(spine=(-4,0,0),head=(-8,0,0),wing=(-52,-50,-16),FR=(0,.12,.26,30))),(.45,K(spine=(-4,0,0),head=(-9,-10,0),wing=(-56,-54,-18),FR=(0,.12,.28,30))),(.68,K(spine=(-4,0,0),head=(-9,10,0),wing=(-52,-50,-16),FR=(0,.12,.26,30))),(.86,K(wing=(6,8,4))),(1,{})],breathe(2,3),False)
    C['taunt']=(2.0,[(0,{}),(.18,K(turn=(-10,0,0),spine=(-5,0,0),wing=(-44,-20,-10),FR=(0,.10,.44,20))),(.30,K(hips=(0,-.04,.04),turn=(2,0,0),spine=(5,0,0),head=(4,0,0),wing=(-10,-60,-10),FR=(0,.14,0,0))),(.50,K(head=(-6,-12,0),wing=(-30,-52,-10),FR=(0,.14,0,0))),(.72,K(head=(-6,12,0),wing=(-30,-52,-10),FR=(0,.14,0,0))),(.88,K(wing=(0,-8,0),FR=(0,.05,.04,10))),(1,{})],None,False)
    C['watch']=(3.6,[(0,{}),(.2,K(spine=(0,-8,0),head=(2,-42,0))),(.42,K(spine=(0,-8,0),head=(0,-46,0))),(.62,K(spine=(0,8,0),head=(2,42,0))),(.82,K(spine=(0,8,0),head=(0,46,0))),(1,{})],breathe(2,3),False)
    LIE=dict(hips=(0,-.60,.03),turn=(0,0,-4),spine=(4,0,-3),head=(44,-12,8),wing=DOWN,FR=(.03,.34,.02,6),FL=(.03,.28,.02,6),HR=(.07,.20,.02,4),HL=(.07,.24,.02,4))
    C['death']=(2.0,[(0,{}),(.13,K(hips=(0,-.03,-.09),turn=(-5,3,2),spine=(-7,5,3),head=(-22,8,5),wing=(-30,-50,-8),FR=(0,.05,.12,18))),(.32,K(hips=(0,-.16,.02),turn=(9,2,0),spine=(7,2,0),head=(12,3,3),wing=(-26,-20,-8),FR=(.02,-.10,.02,44),FL=(.02,-.04,.02,40))),(.50,K(hips=(0,-.34,.02),turn=(10,0,-1),spine=(4,0,-1),head=(26,-4,4),wing=(-44,-24,-12),FR=(.03,.14,.04,30),FL=(.03,.12,.04,30),HR=(.03,.08,.0,18),HL=(.03,.10,.0,18))),(.66,K(**LIE)),(.73,K(**{**LIE,'head':(38,-12,8),'hips':(0,-.585,.03),'wing':(-64,-20,-14)})),(1,K(**LIE))],None,False)
    for n,(T,k,e,l) in C.items():
        for u,v in k:
            for q in PW:v.setdefault(q,Mv.stand[q])
            v.setdefault('grip',(1,))
    return C
def every(Mv,C,names):      # all the clips, one a core
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    global _one
    def _one(n):T,k,e,l=C[n];return n,Mv.clip(T,k,e,l)
    with ProcessPoolExecutor(int(os.environ.get('N','4')),mp_context=mp.get_context('fork')) as ex:return dict(ex.map(_one,names))
def pair(tag,names):      # the second is a mirror of the first and a little behind; the seat goes where they go, and the flame leans away from the way it moves
    I=json.load(open(tag+'.json'));Bn=json.load(open(tag+'-bones.json'));JJ={k:np.array(v) for k,v in I['joints'].items()};UP=Bn['up'];gap=Bn['gap']
    class P_:pass
    P=P_();P.B=[b for b in Bn['order'] if not b.startswith(('b_','seat','lamp','flame'))];P.UP={b:UP[b] for b in P.B};P.J={b:JJ[b]+([gap,0,0] if b!='root' else [0,0,0]) for b in P.B};Mv=Seat(P);C=seated();A=every(Mv,C,names);R={};mir=np.diag([-1.,1,1]);nm=lambda b:b.replace('_L_','_#_').replace('_R_','_L_').replace('_#_','_R_')
    for n in names:
        T,_,_,loop=C[n];fa=A[n]['frames'];N=len(fa);lag=(int(N*.08) if loop else max(1,int(round(1.2)))) if n!='walk' else 0;out=[]
        for i in range(N):
            j=(i-lag)%(N-1) if loop else max(0,i-lag);j=N-1 if i==N-1 and not loop else j;u=i/(N-1);G={'root':np.eye(3)};X={'root':np.zeros(3)};g,p=fa[i];h,q=fa[j]
            for b in P.B:
                if b=='root':continue
                G[b]=g[b];X[b]=p[b]-[gap,0,0];G['b_'+b]=mir@h[nm(b)]@mir;X['b_'+b]=q[nm(b)]*[-1,1,1]+[gap,0,0]
            o=(p['hips']-P.J['hips']+(q['hips']-P.J['hips']))/2;o[0]=0;o[1]=max(0,o[1]);tilt=rx(float(o[1])*18);G['seat']=tilt;X['seat']=JJ['seat']+o
            for b in ('lamp',):G[b]=tilt;X[b]=X['seat']+tilt@(JJ[b]-JJ['seat'])
            t=u*T;w=tau*(np.round(T*3)/T if loop else 3)*t;die=ease(u,.30,.46) if n=='death' else 0.;G['flame']=Rt.from_euler('XYZ',[7*S_(w)+(-14 if n=='walk' else 0)*(1 if loop else 0),w*180/np.pi*(1 if loop else 1)*0,6*S_(2*w+1.)],degrees=True).as_matrix();X['flame']=X['lamp']+tilt@(JJ['flame']-JJ['lamp'])+[0,.004*S_(2*w)-.16*die,0]
            out.append((G,X))
        rot={}
        for b in Bn['order']:
            up=UP[b];q=Rt.from_matrix(np.array([(G[up].T if up else np.eye(3))@G[b] for G,X in out])).as_quat()
            for i in range(1,N):
                if q[i]@q[i-1]<0:q[i]*=-1
            rot[b]=q
        R[n]=dict(t=A[n]['t'],rot=rot,move=dict(hips=np.array([X['hips'] for G,X in out])),frames=out)
    write(tag,C,R,JJ,slide=['b_hips','seat','lamp','flame'])
if __name__=='__main__':
    only=sys.argv[2].split(',') if len(sys.argv)>2 else None
    if STAR==2:P=figure(tag);Mv=Prowler(P,[dict(bones=[f'tail_{i}' for i in range(1,6)],tip=(0,.35,-1.25),k=[300,240,190,150,130],c=9,g=.4,lim=[26,34,40,46,50],hit=[('hind_L_2','hind_L_3',.07),('hind_R_2','hind_R_3',.07)],r=.03)],dict(FR=(0,.04,0,0),FL=(0,-.05,0,0),HR=(0,-.05,0,0),HL=(0,.05,0,0)));C=standing(Mv);run(tag,Mv,C,only)
    elif STAR==1:P=figure(tag);run(tag,Seat(P),seated(),only)
    else:pair(tag,only or list(seated()))
