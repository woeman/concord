# How the Sea-horse of Byblos moves: a horse as far as the ribs and a fish after them. python seahorse_moves.py STAR [clip,clip]
# The forehooves are placed and the legs reach for them. The tail is a line of joints that is told how to bend, then follows through on springs.
#   chest  the forehand against the hips (nod, turn, lean)    neck  against the chest    head  its own way
#   FR FL  a hoof from where it stands: (out, forward, lift, heel up)     hold  1: it keeps to the ground, 0: it is carried with the chest (then out, forward, lift are from its place there)
#   curl  how much tighter the tail coils (degrees a joint)   lash  how far it swings to his left (degrees a joint)   fan  the flukes open (degrees)
#   wing (raise, sweep back, bend)
import sys,os,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from move import *
def rx(a):return Rt.from_rotvec([np.radians(a),0,0]).as_matrix()
S_=np.sin;tau=2*np.pi;ease=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
class Swimmer(Mover):
    BASE=dict(hips=(0,0,0),turn=(0,0,0),chest=(0,0,0),neck=(0,0,0),head=(0,0,0),jaw=(0,),FR=(0,0,0,0),FL=(0,0,0,0),hold=(1,1),wing=(0,0,0),curl=(0,),lash=(0,),fan=(0,),uncoil=(0,))
    def __init__(s,P,chains=(),stand={}):
        s.P=P;s.J=P.J;s.UP=P.UP;s.chains=list(chains);s.stand={**s.BASE,**stand};s.kids=[b for b in P.B if b not in {q for c in s.chains for q in c['bones']}]
    def solve(s,v):
        J=s.J;G={'root':np.eye(3)};X={'root':np.zeros(3)};at=lambda n:X[s.UP[n]]+G[s.UP[n]]@(J[n]-J[s.UP[n]])
        def put(n,R):X[n]=at(n);G[n]=R
        H=eu(v['turn']);G['hips']=H;X['hips']=J['hips']+v['hips'];C=H@eu(v['chest']);put('chest',C);hd=eu(v['head']);nk=C@eu(v['neck']);put('neck_1',part(C@np.eye(3),1)@part(C.T@nk,.5));put('neck_2',between(nk,hd,.35));put('head',hd);put('jaw',hd@rx(float(v['jaw'][0])))
        for k,(S,m) in enumerate((('R',-1),('L',1))):
            B=[f'fore_{S}_{i}' for i in range(5)];a,b,c,d=[J[q] for q in B[1:]];f=v['F'+S];h=float(np.ravel(v['hold'])[k]);o=np.array([f[0]*m,f[2],f[1]]);X[B[0]]=at(B[0]);T=(d+o)*h+(X['chest']+C@(d+o-J['chest']))*(1-h);base=between(C,np.eye(3),h)
            q=C@(a-J[B[0]]);w=T-X[B[0]];G[B[0]]=part(least(q,w),.24)@C;A=X[B[0]]+G[B[0]]@(a-J[B[0]]);heel=f[3];Rm=base@rx(heel);u0,f0=b-a,c-b;la,lb=np.linalg.norm(u0),np.linalg.norm(f0)
            for _ in range(3):
                W=T-Rm@(d-c)-A;l=np.linalg.norm(W)
                if l<=(la+lb)*.994 or h<.5:break
                heel+=min(26,(l-(la+lb)*.99)*260);Rm=base@rx(heel)
            r=np.clip(l,abs(la-lb)+.06,(la+lb)*.997);n=n_(W);W=n*r;n0=n_(c-a);q0=n_(u0-n0*(u0@n0));qw=C@n_(q0*[.2,0,1]);q=n_(qw-n*(qw@n));x=(r*r+la*la-lb*lb)/(2*r);y=np.sqrt(max(0,la*la-x*x));e=n*x+q*y;h0,h1=np.cross(q0,n0),np.cross(q,n)
            G[B[1]]=carry(u0,h0,e,h1);G[B[2]]=carry(f0,h0,W-e,h1);X[B[1]]=A;X[B[2]]=A+e;X[B[3]]=A+W;G[B[3]]=Rm;X[B[4]]=A+W+Rm@(d-c);G[B[4]]=between(base,Rm,np.clip(f[2]*4,0,.9) if h>.5 else .9)@rx(0)
            ra,sw,bd=v['wing'];w=lambda a_,b_:Rt.from_euler('YZ',[b_*m,a_*m],degrees=True).as_matrix();put(f'wing_{S}_1',C@w(ra,sw));put(f'wing_{S}_2',G[f'wing_{S}_1']@w(bd*.6,sw*.25));put(f'wing_{S}_3',G[f'wing_{S}_2']@w(bd,sw*.25))
        R=H;cu,la_,un=float(v['curl'][0]),float(v['lash'][0]),float(v['uncoil'][0])
        for i in range(1,9):R=R@rx(-cu*(1. if i>1 else .6)+un*(0 if i<3 else 1))@Rt.from_rotvec([0,-np.radians(la_)*(.5+.1*i),0]).as_matrix();put(f'tail_{i}',R)
        for _ in range(5):      # the tail never goes through the floor: it is lifted from the root just as far as it must be
            low=[X[f'tail_{i}'][1]-GIRTH[i-1]*.95 for i in range(2,9)]+[(X['tail_8']+G['tail_8']@(q-J['tail_8']))[1] for q in TIPS];d=-min(low)
            if d<.004:break
            for i in range(1,9):
                k=min(1,i/3);t=X['tail_8']-X['tail_1'];ax=n_(np.cross(t,[0,1.,0]));R=Rt.from_rotvec(ax*d*.95*k).as_matrix()@G[f'tail_{i}'];put(f'tail_{i}',R)
        fa=np.radians(float(v['fan'][0]))
        for S,m in (('L',1),('R',-1)):put(f'fin_{S}',G['tail_8']@Rt.from_rotvec(FAX*fa*m).as_matrix())
        for n in s.kids:
            if n not in G:put(n,G[s.UP[n]])
        return G,X
STAR=int(sys.argv[1]);tag=f's{STAR}';I=json.load(open(tag+'.json'));Bn=json.load(open(tag+'-bones.json'))
GIRTH=Bn['girth'];TIPS=[np.array(q) for q in Bn['tips']]
class P_:pass
P=P_();P.B=Bn['order'];P.UP=Bn['up'];P.J={k:np.array(v) for k,v in I['joints'].items()};J=P.J
FAX=n_(np.array([.25,.95,-.15]))
DL={1:.03,2:.03,3:.12}[STAR]      # how much higher the larger body lies when he has fallen
UP=STAR==3      # at three stars he rears, balanced on the coil of his tail
REAR=dict(hips=(0,.185,-.10),turn=(-46,0,0),chest=(2,0,0),neck=(4,5,0),head=(4,9,0),hold=(0,0),FR=(.02,.16,.30,58),FL=(.02,.27,.12,34),curl=(-3,),wing=(4,-4,2))
LOW=dict(chest=(-5,0,0),neck=(-15,6,0),head=(0,10,0),curl=(9,),FR=(0,.05,0,0),FL=(0,-.05,0,0),wing=(0,0,0))
STAND=REAR if UP else LOW
def tips(i):a=J[f'mane_{i}_2'];return a+n_(a-J[f'mane_{i}_1'])*.26
Mv=Swimmer(P,[dict(bones=[f'mane_{i}_1',f'mane_{i}_2'],tip=tips(i),k=[150,80],c=7.5,g=.6,lim=[15,24]) for i in (1,2,3)],STAND)
A=lambda **k:{q:tuple(np.array(STAND.get(q,Mv.BASE[q]),float)+np.array(w,float)) for q,w in k.items()}      # a pose, given as what it adds to how he stands
def alive(n=1,a=1.):
    def f(u,v):
        w=S_(tau*u*n);z=lambda p:S_(tau*u*n-p);v['hips']=v['hips']+[0,.010*a*w,.004*a*z(.6)];v['turn']=v['turn']+[(-1.4 if UP else -.5)*a*w,0,0];v['chest']=v['chest']+[1.0*a*z(.5),0,0];v['neck']=v['neck']+[1.4*a*z(.8),0,0];v['wing']=v['wing']+[(4. if UP else 2.)*a*z(.4),0,(3. if UP else 1.5)*a*z(1.1)];v['lash']=v['lash']+2.0*a*z(1.2);v['curl']=v['curl']+.8*a*z(.4);v['fan']=v['fan']+5*a*z(2.);v['jaw']=v['jaw']+1.0*a*(1+w)
    return f
def paw(n):      # the forelegs tread the air
    b=alive(n)
    def f(u,v):b(u,v);w=tau*u*n;v['FR']=v['FR']+[0,.05*S_(w),.05*np.cos(w),12*S_(w)];v['FL']=v['FL']+[0,-.05*S_(w),-.05*np.cos(w),-12*S_(w)]
    return f
def go(u,v):
    if UP:      # he swims through the air, upright, the tail driving
        w=tau*u;v['hips']=v['hips']+[0,.05*S_(2*w),0];v['turn']=v['turn']+[8+4*S_(2*w+.6),3*S_(w),3*S_(w)];v['lash']=v['lash']+9*S_(w-.6);v['curl']=v['curl']+3*S_(2*w);v['fan']=v['fan']+12*S_(w-2);v['wing']=v['wing']+[16*S_(2*w),0,-10*S_(2*w-.9)];v['FR']=v['FR']+[0,.13*S_(w),.09*np.cos(w),20*S_(w)];v['FL']=v['FL']+[0,-.13*S_(w),-.09*np.cos(w),-20*S_(w)];v['neck']=v['neck']+[4*S_(2*w+1),0,0];return
    d=.56;st=.42;w=tau*u      # a trot on two legs, the tail sculling behind
    for L,ph in (('FL',0),('FR',.5)):
        x=(u-ph)%1;y=np.zeros(4)
        if x<d:q=x/d;y[1]=st*(.5-q);y[3]=16*ease(q,.75,1)
        else:q=(x-d)/(1-d);e=q*q*(3-2*q);y[1]=st*(e-.5);y[2]=.20*S_(np.pi*q)**1.1;y[3]=78*S_(np.pi*min(1,q*1.12))*(1-q*.8)
        v[L]=y
    v['hips']=np.array([.014*S_(w),.004+.022*np.cos(2*w+2.4),0]);v['turn']=np.array([1.8*S_(2*w+.4),3*S_(w),2.5*S_(w)]);v['chest']=np.array([1.5*S_(2*w),-3*S_(w),-2*S_(w)]);v['neck']=v['neck']+[3*S_(2*w+1.),0,0];v['head']=v['head']+[4+2.5*S_(2*w+.2),0,0];v['lash']=v['lash']+8*S_(w-.7);v['curl']=v['curl']-2+2*S_(2*w);v['fan']=v['fan']+10*S_(w-2.2);v['wing']=v['wing']+[5+5*S_(2*w),4,-4+4*S_(2*w-.8)]
C={}
C['idle']=(4.8,[(0,{}),(.32,A(head=(-2,-9,0))),(.55,A(head=(3,8,1))),(.78,A(head=(0,4,0))),(1,{})],paw(2) if UP else alive(2),True)
C['walk']=(1.5 if UP else .86,[(0,{}),(1,{})],go,True)
# he strikes from two spaces off: a wave thrown from a wing, from the other, a stamp, and the tail brought round
def fling(a):
    m='FR' if a>0 else 'FL'
    if UP:return (1.1,[(0,{}),(.26,A(turn=(-8,-16*a,-4*a),chest=(0,-10*a,0),head=(-6,8*a,0),wing=(22,-16,12),hips=(0,.05,-.06),**{m:(0,.0,.16,20)})),(.42,A(turn=(16,12*a,3*a),chest=(4,10*a,0),head=(8,4*a,0),jaw=(14,),wing=(-34,22,-20),hips=(0,-.02,.14),**{m:(0,.22,-.02,-20)})),(.56,A(turn=(13,12*a,3*a),wing=(-30,18,-14),hips=(0,-.02,.12),jaw=(8,))),(1,{})],None,False)
    return (1.05,[(0,{}),(.26,A(hips=(0,.02,-.08),turn=(-7,-8*a,-2*a),chest=(-3,-8*a,0),head=(-8,6*a,0),wing=(34,-14,16),**{m:(0,-.02,.10,40)})),(.42,A(hips=(0,-.03,.12),turn=(5,8*a,2*a),chest=(5,8*a,0),head=(10,0,0),jaw=(12,),wing=(-30,24,-18),**{m:(0,.14,.0,0)})),(.58,A(hips=(0,-.03,.10),turn=(4,7*a,2*a),head=(8,0,0),jaw=(6,),wing=(-26,20,-14),**{m:(0,.14,0,0)})),(1,{})],None,False)
C['attack']=fling(1);C['attack2']=fling(-1)
C['attack3']=(1.15,[(0,{}),(.30,A(hips=(0,.12,-.10),turn=(-14 if UP else -34,0,0),neck=(6,0,0),head=(-6,0,0),jaw=(16,),wing=(24,-8,12),curl=(-3 if UP else -8,),FR=(0,.10,.18,30) if UP else (.0,.30,.62,70),FL=(0,.02,.22,40) if UP else (.0,.16,.56,80))),(.46,A(hips=(0,-.16,.18) if UP else (0,-.05,.08),turn=(44 if UP else 7,0,0),chest=(4,0,0),head=(12,0,0),jaw=(8,),wing=(-20,12,-12),curl=(8 if UP else 2,),FR=(0,.10,-.10,-40) if UP else (.02,.16,0,0),FL=(0,.02,-.02,-24) if UP else (.02,.10,0,0))),(.62,A(hips=(0,-.12,.14) if UP else (0,-.05,.06),turn=(36 if UP else 5,0,0),head=(10,0,0),curl=(7 if UP else 1,),FR=(0,.10,-.08,-38) if UP else (.02,.16,0,0),FL=(0,.02,-.02,-22) if UP else (.02,.10,0,0))),(1,{})],None,False)
C['attack4']=(1.2,[(0,{}),(.24,A(turn=(0,-16,0),chest=(0,-10,0),head=(0,22,0),lash=(-9,),wing=(10,0,6),hips=(0,-.02,-.04))),(.46,A(turn=(6,40,3),chest=(0,14,0),head=(4,-28,0),lash=(11 if UP else 17,),uncoil=(2 if UP else 9,),wing=(-14,14,-8),fan=(22,),hips=(0,.03,.08),jaw=(10,))),(.60,A(turn=(5,44,2),chest=(0,12,0),head=(4,-26,0),lash=(10 if UP else 13,),uncoil=(1.5 if UP else 6,),fan=(10,),hips=(0,.02,.06))),(1,{})],None,False)
# Purple Wake: he gathers on the coil, and goes down the row like a breaking wave
C['cast']=(1.7,[(0,{}),(.24,A(hips=(0,-.04 if UP else .10,-.20),turn=(-10 if UP else -40,0,0),neck=(10,0,0),head=(-10,0,0),jaw=(20,),wing=(30,-14,16),curl=(4 if UP else -9,),FR=(0,0,.10,20) if UP else (0,.28,.60,70),FL=(0,.06,.12,20) if UP else (0,.18,.52,80))),(.34,A(hips=(0,-.05 if UP else .11,-.22),turn=(-12 if UP else -42,0,0),neck=(10,0,0),head=(-14,0,0),jaw=(26,),wing=(34,-16,18),curl=(5 if UP else -9,),FR=(0,.02,.12,20) if UP else (0,.30,.62,66),FL=(0,.04,.14,20) if UP else (0,.16,.55,80))),
   (.48,A(hips=(0,.02,.46),turn=(44 if UP else 8,0,0),chest=(-6,0,0),neck=(-14,0,0),head=(10,0,0),jaw=(18,),wing=(-20,40,-18),curl=(9 if UP else -3,),uncoil=(12,),fan=(14,),FR=(0,.20,-.04,-30) if UP else (.02,.62,.26,30),FL=(0,.02,.05,0) if UP else (.02,.50,.12,40))),(.62,A(hips=(0,-.02,.40),turn=(40 if UP else 5,0,0),chest=(-4,0,0),neck=(-10,0,0),head=(8,0,0),jaw=(10,),wing=(-16,36,-14),curl=(8 if UP else -2,),uncoil=(8,),FR=(0,.18,-.04,-26) if UP else (.02,.44,0,0),FL=(0,.02,.04,0) if UP else (.02,.34,0,0))),(.82,A(hips=(0,.02,.12),head=(-4,0,0),wing=(8,6,4),FR=(0,.02,.02,0) if UP else (0,.14,.06,24),FL=(0,.02,.02,0) if UP else (0,.10,0,0))),(1,{})],None,False)
C['hit']=(.5,[(0,{}),(.24,A(hips=(.02,-.02,-.08),turn=(-7,-6,4),chest=(-3,-8,4),neck=(-6,0,0),head=(-14,-16,8),jaw=(14,),wing=(12,8,8))),(.55,A(hips=(.01,-.01,-.03),head=(-2,-5,3),jaw=(5,))),(1,{})],None,False)
C['hit2']=(.55,[(0,{}),(.28,A(hips=(-.02,-.06,-.04),turn=(8,6,-5),chest=(4,8,-4),neck=(10,0,0),head=(20,12,-8),jaw=(4,),wing=(-12,14,-8))),(.55,A(hips=(-.01,-.03,-.01),head=(8,4,-3))),(1,{})],None,False)
C['salute']=(2.2,[(0,{}),(.32,A(turn=(18 if UP else 9,0,0),chest=(6,0,0),neck=(14,0,0),head=(34,0,0),wing=(-24,20,-14),hips=(0,-.05,-.03),FR=(0,.14,.0,0) if not UP else (0,.06,-.04,-20),FL=(0,-.10,.0,14) if not UP else (0,-.05,.06,24))),(.62,A(turn=(18 if UP else 9,0,0),chest=(6,0,0),neck=(14,0,0),head=(36,0,0),wing=(-25,20,-14),hips=(0,-.05,-.03),FR=(0,.14,0,0) if not UP else (0,.06,-.04,-20),FL=(0,-.10,0,14) if not UP else (0,-.05,.06,24))),(.85,A(head=(-6,0,0),wing=(6,0,4))),(1,{})],None,False)
shake=lambda a,b:(lambda u,v:(lambda k:v.__setitem__('head',v['head']+[1.6*k*S_(u*92),1.4*k*S_(u*70),0]))(ease(u,a,a+.1)*(1-ease(u,b-.1,b))))
C['display']=(2.8,[(0,{}),(.14,A(hips=(0,-.06,-.04),head=(8,0,0),wing=(-20,16,-12),curl=(3,))),(.32,A(hips=(0,.14,-.12),turn=(-16 if UP else -44,0,0),neck=(8,0,0),head=(-20,0,0),jaw=(24,),wing=(30,-16,18),curl=(-3 if UP else -9,),FR=(0,.10,.16,20) if UP else (0,.30,.66,64),FL=(0,.0,.20,40) if UP else (0,.14,.56,84),fan=(16,))),(.44,A(hips=(0,.14,-.12),turn=(-15 if UP else -43,3,0),neck=(8,0,0),head=(-20,8,0),jaw=(26,),wing=(4,-4,2),curl=(-3 if UP else -9,),FR=(0,.0,.20,40) if UP else (0,.14,.56,84),FL=(0,.10,.16,20) if UP else (0,.30,.66,64))),(.56,A(hips=(0,.14,-.12),turn=(-16 if UP else -44,-3,0),neck=(8,0,0),head=(-20,-8,0),jaw=(25,),wing=(30,-16,18),curl=(-3 if UP else -9,),FR=(0,.10,.16,20) if UP else (0,.30,.66,64),FL=(0,.0,.20,40) if UP else (0,.14,.56,84))),(.74,A(hips=(0,-.05,.03),turn=(3,0,0),head=(8,0,0),jaw=(6,),wing=(-18,12,-10))),(1,{})],shake(.3,.66),False)
C['taunt']=(2.0,[(0,{}),(.18,A(neck=(-6,0,0),head=(-12,0,0),wing=(16,0,8))),(.34,A(hips=(0,-.02,.06),neck=(8,0,0),head=(14,-12,0),jaw=(26,),wing=(26,-12,14),lash=(5,),FR=(0,.10,.10,30))),(.50,A(neck=(-4,0,0),head=(-10,0,0),jaw=(20,),wing=(20,-10,10),FR=(0,.06,0,0))),(.68,A(hips=(0,-.02,.06),neck=(8,0,0),head=(14,12,0),jaw=(24,),wing=(26,-12,14),lash=(-5,),FL=(0,.12,.10,30))),(1,{})],shake(.26,.8),False)
C['watch']=(3.3,[(0,{}),(.20,A(neck=(0,-18,0),head=(-3,-44,2))),(.40,A(neck=(0,-18,0),head=(-5,-46,2))),(.62,A(neck=(0,18,0),head=(-3,44,-2))),(.80,A(neck=(0,18,0),head=(-1,44,-2))),(1,{})],alive(1),False)
# the legs fold, he tries once to rise, and he rolls onto his side with the tail going slack
C['death']=(2.0,[(0,{}),(.14,A(hips=(0,.03,-.10),turn=(-12,5,3),neck=(-8,0,0),head=(-26,10,6),jaw=(26,),wing=(26,-8,14),FR=(0,.06,.12,30))),(.34,dict(hips=(0,-.36,.0),turn=(14,3,3),chest=(4,0,0),neck=(10,0,0),head=(26,4,8),jaw=(8,),wing=(-16,18,-12),hold=(1,1),FR=(.04,-.20,.03,88),FL=(.04,-.10,.03,86),curl=(-1,),uncoil=(4,))),(.48,dict(hips=(0,-.28,-.02),turn=(4,0,0),chest=(-2,0,0),neck=(-8,0,0),head=(-6,-6,0),jaw=(20,),wing=(6,8,2),hold=(1,1),FR=(.04,-.14,.03,80),FL=(.04,-.06,.03,76),uncoil=(4,))),
   (.70,dict(hips=(-.16,-.55+DL,.0),turn=(2,-8,-74),chest=(2,-4,-4),neck=(6,0,-4),head=(8,-12,-82),jaw=(10,),wing=((58,34,16) if UP else (38,30,8)),hold=(.0,.0),FR=(.0,.10,.12,50),FL=(-.02,.0,.16,66),curl=(-6,),uncoil=(3,),fan=(10,))),(.77,dict(hips=(-.16,-.53+DL,.0),turn=(2,-8,-72),head=(6,-12,-78),wing=((52,34,14) if UP else (34,30,6)))),(1,dict(hips=(-.17,-.56+DL,.0),turn=(2,-8,-77),chest=(2,-4,-4),neck=(8,0,-4),head=(10,-12,-86),jaw=(7,),wing=((66,36,20) if UP else (44,32,10)),hold=(0,0),FR=(.0,.06,.14,58),FL=(-.02,-.04,.18,74),curl=(-7,),uncoil=(3,),fan=(-8,)))],None,False)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    def one(n):T,k,e,l=C[n];return n,Mv.clip(T,k,e,l)
    with ProcessPoolExecutor(int(os.environ.get('N','3')),mp_context=mp.get_context('fork')) as ex:write(tag,C,dict(ex.map(one,sys.argv[2].split(',') if len(sys.argv)>2 else list(C))),J)
