# How the Worm of Haftvad moves: one star rocks and hops in its apple; the others heave themselves along in humps, and strike with the whole front of the body.
# python haftvad_moves.py STAR [clip,clip]
import sys,os,json,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from serpent import *
STAR=int(sys.argv[1]);tag=f'hv{STAR}';I=json.load(open(tag+'.json'));Bn=json.load(open(tag+'-bones.json'));K=pickle.load(open(tag+'-line.pkl','rb'))
class P_:pass
P=P_();P.B=Bn['order'];P.UP=Bn['up'];P.J={k:np.array(v) for k,v in I['joints'].items()};J=P.J
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'haftvad.py')).read();ns=dict(np=np,A_=np.array,smooth=smooth,curve=curve,STAR=STAR);exec(src[src.index('SHAPE={'):src.index('C,hip=line()')],ns)      # the line is the maker's own
S=Serpent(K['C'],K['hip'],K['NB'],K['CB']);sn=np.sin;tau=2*np.pi;ONE=STAR==1
chains=[]
if STAR==3:chains=[dict(bones=[f'mane_{k}'],tip=J[f'mane_{k}']+np.array(d,float),k=[150],c=9,g=1.,lim=[26]) for k,d in (('T',(0,.12,-.28)),('B',(0,-.10,-.30)),('L',(.20,-.22,-.05)),('R',(-.20,-.22,-.05)),('F',(0,-.32,.06)))]
class Worm(Slither):
    def lay(s,v,G,X):
        if not ONE:return super().lay(v,G,X)
        a=[float(v['tip'][0])+85*float(v['slide'][0])+70*float(v['lean'][1]),float(v['turn'][0]),float(v['tip'][1])+70*float(v['lean'][0])];R=eu(a);G['hips']=R;lift=.13*np.hypot(np.sin(np.radians(a[0])),np.sin(np.radians(a[2])));X['hips']=R@J['hips']+v['hips']+[0,lift,float(v['slide'][0])*.35]      # the apple is tipped about where it stands
def rest(s,v,G,X):      # arms, hooks, fort, wheels and flags follow the body, each with a way of its own
    for b in P.B:
        if b in ('root','hips') or b.startswith(('neck','coil','mane')) or b=='head':continue
        u=P.UP[b];X[b]=X[u]+G[u]@(J[b]-J[u]);R=np.eye(3)
        if b=='jaw':R=eu((float(v['jaw'][0]),0,0))
        elif b.startswith('fang'):m=1 if b.endswith('L') else -1;R=eu((-.25*float(v['jaw'][0]),0,m*(float(v['hook'][0])+.55*float(v['jaw'][0]))))
        elif b.startswith('arm'):m=1 if b[5]=='L' else -1;w=v['armL' if m>0 else 'armR']*(1. if b[4]=='a' else .7);R=eu((-w[0],-m*w[1]*.4,m*w[1])) if b[-1]=='1' else eu((-w[2],0,0))
        elif b=='fort':G[b]=part(G['hips'],.45)@eu((float(v['deck'][0]),0,float(v['deck'][1])));continue
        elif b.startswith('wheel'):i=int(b[-1])-1;R=eu((float(v['spin'][0])*(1,-1,1,-1,1,-1)[i],0,0))
        elif b.startswith('flag'):i=int(b[-1]);R=eu((0,float(v['wind'][0])*sn(v['wind'][1]+i*1.7)+8,0))
        G[b]=G[u]@R
OPEN={1:4,2:5,3:7}[STAR]
Mv=Worm(P,S,(lambda v:ns['line'](v)[0]),None,chains,dict(head=(4,0,0),jaw=(OPEN,),hook=(0,),up=(0,),tip=(0,0),armL=(0,0,0),armR=(0,0,0),deck=(0,0),spin=(0,),wind=(16,0)),rest)
def alive(n=1,a=1.):      # breath goes along it like a swallow; the wheels never stop
    def f(u,v):
        w=sn(tau*u*n);v['n1']=v['n1']+[1.6*a*w,0,0];v['n2']=v['n2']+[-2.2*a*sn(tau*u*n-.8),1.5*a*sn(tau*u*n+1),0];v['jaw']=v['jaw']+2.2*a*(1+w);v['hook']=v['hook']+5*a*max(0,sn(tau*u*n*2+.6))**2;v['armL']=v['armL']+np.array([5*sn(tau*u*n+.4),2*w,7*sn(tau*u*n)])*a;v['armR']=v['armR']+np.array([5*sn(tau*u*n+2.4),2*w,7*sn(tau*u*n+2.)])*a;v['deck']=v['deck']+[.7*a*w,.6*a*sn(tau*u*n-.5)];v['spin']=v['spin']+36*round(SP*T_[0]/36)*u;v['wind']=np.array([16,tau*u*max(1,round(T_[0]*1.1))])
    return f
SP=75;T_=[1.]      # how fast the wheels turn, in degrees a second; the length of the movement being made
def idle(u,v):
    alive(2)(u,v);w=sn(tau*u);z=sn(tau*u-.8);v['n2']=v['n2']+[0,6*w,4*z];v['n3']=v['n3']+[3*sn(2*tau*u),7*z,-4*w];v['head']=v['head']+[3*sn(2*tau*u-.7),9*sn(tau*u-1.3),-3*w];v['wave']=np.array([.022,tau*u*2]);v['tail']=np.array([.6,tau*u*2])
    if ONE:v['tip']=np.array([2.5*sn(2*tau*u),2.5*w])
def walk(u,v):
    alive(1,.5)(u,v);w=sn(tau*u);z=np.cos(tau*u);b=sn(2*tau*u)
    if ONE:      # it throws its weight forward, and the apple hops after it
        k=u*2%1;s=1 if u<.5 else -1;h=max(0,sn(np.pi*np.clip((k-.30)/.55,0,1)));v['hips']=np.array([0,.17*h,0]);v['tip']=np.array([-9*sn(np.pi*np.clip(k/.42,0,1))+17*h-7*sn(np.pi*np.clip((k-.80)/.2,0,1)),6*s*h]);v['turn']=np.array([7*w]);v['n1']=v['n1']+[-6+20*sn(np.pi*np.clip(k/.6,0,1)),0,0];v['n2']=v['n2']+[4+18*sn(tau*k-.5),5*w,0];v['n3']=v['n3']+[8*sn(tau*k-1.4),4*w,0];v['head']=v['head']+[7*sn(tau*k-2.),4*w,0];return
    v['wave']=np.array([.21,tau*u]);v['slide']=np.array([.07*sn(tau*u-1.2)]);v['up']=np.array([.05+.05*sn(tau*u-2.2)]);v['n1']=v['n1']+[8+8*sn(tau*u-1.6),5*w,3*z];v['n2']=v['n2']+[9+8*sn(tau*u-2.2),6*w,4*z];v['n3']=v['n3']+[5+6*sn(tau*u-2.8),5*w,-3*z];v['head']=v['head']+[2+4*sn(tau*u-3.3),4*w,-2*z];v['tail']=np.array([1.,tau*u])
    v['armL']=np.array([22*w,4,16*sn(tau*u-.9)]);v['armR']=np.array([-22*w,4,-16*sn(tau*u-.9)]);v['deck']=np.array([4*sn(tau*u-.6),3.*sn(tau*u+.6)])
C={};F={1:1.12,2:1.,3:.96}[STAR]
def k_(**q):      # nods of the neck are given for the middle star
    for n in ('n1','n2','n3'):
        if n in q:q[n]=(q[n][0]*F,)+tuple(q[n][1:])
    return q
REST={}
C['idle']=(4.8,[(0,REST),(1,REST)],idle,True)
C['walk']=(1.2 if not ONE else 1.1,[(0,REST),(1,REST)],walk,True)
def bite(s):      # it draws its whole front back, and throws it
    a,b=('armL','armR') if s>0 else ('armR','armL')
    return [(0,{}),(.25,k_(n1=(-16,4*s,3*s),n2=(-26,12*s,8*s),n3=(-22,18*s,5*s),head=(8,12*s,8*s),jaw=(12,),slide=(-.10,),lean=(-.02*s,-.06),**{a:(-30,16,10),b:(-24,14,10)})),(.34,k_(n1=(-18,4*s,3*s),n2=(-29,12*s,8*s),n3=(-25,18*s,5*s),head=(-10,10*s,8*s),jaw=(38,),slide=(-.12,),lean=(-.02*s,-.07),**{a:(-34,18,10),b:(-28,16,10)})),
      (.455,k_(n1=(27,-3*s,-3*s),n2=(46,-6*s,-5*s),n3=(40,-6*s,0),head=(12,-6*s,-8*s),jaw=(44,),slide=(.15,),lean=(.02*s,.10),deck=(6,0),**{a:(62,2,30),b:(44,4,24)})),(.51,k_(n1=(29,-3*s,-3*s),n2=(49,-8*s,-5*s),n3=(43,-8*s,0),head=(22,-9*s,-12*s),jaw=(0,),hook=(-8,),slide=(.16,),lean=(.02*s,.11),deck=(5,0),**{a:(58,2,34),b:(42,4,28)})),(.64,k_(n1=(18,0,0),n2=(30,-4*s,0),n3=(24,-4*s,0),head=(14,-4*s,8*s),jaw=(8,),slide=(.09,),lean=(0,.06),**{a:(26,4,14),b:(20,4,12)})),(1,{})]
C['attack']=(1.15,bite(1),alive(1,.3),False)
C['attack2']=(1.15,bite(-1),alive(1,.3),False)
# it swings its horns from one side to the other
C['attack3']=(1.2,[(0,{}),(.24,k_(n1=(-2,18,8),n2=(-6,36,14),n3=(2,44,10),head=(26,46,18),turn=(6,),lean=(.04,-.02),armL=(-10,24,0),armR=(20,6,20))),(.32,k_(n1=(-2,20,8),n2=(-6,40,15),n3=(4,48,10),head=(30,50,20),turn=(7,),lean=(.04,-.02),armL=(-12,26,0),armR=(22,6,20))),(.45,k_(n1=(16,-8,-8),n2=(30,-20,-12),n3=(28,-26,-8),head=(24,-18,-22),turn=(-6,),lean=(-.04,.07),slide=(.09,),deck=(0,-5),armL=(30,10,20),armR=(-10,30,10))),(.55,k_(n1=(12,-14,-9),n2=(22,-34,-12),n3=(18,-42,-6),head=(6,-40,-22),turn=(-8,),lean=(-.05,.04),slide=(.08,),deck=(0,-7),armL=(26,8,16),armR=(-14,34,10))),(.74,k_(n1=(4,-5,-3),n2=(7,-12,-4),n3=(5,-14,0),head=(4,-12,-4))),(1,{})],alive(1,.3),False)
# up to its full height, arms wide, and down with all its weight
C['attack4']=(1.35,[(0,{}),(.27,k_(n1=(-20,0,0),n2=(-16,0,0),n3=(-8,0,0),head=(-14,0,0),jaw=(22,),slide=(-.05,),up=(.16,),lean=(0,-.05),armL=(-20,52,-20),armR=(-20,52,-20),deck=(-6,0))),(.40,k_(n1=(-23,0,0),n2=(-20,0,0),n3=(-13,0,0),head=(-22,0,0),jaw=(40,),slide=(-.05,),up=(.19,),lean=(0,-.06),armL=(-24,60,-26),armR=(-24,60,-26),deck=(-7,0))),(.51,k_(n1=(40,0,0),n2=(62,0,0),n3=(66,0,0),head=(48,0,0),jaw=(34,),slide=(.13,),up=(-.04,),lean=(0,.12),armL=(64,8,20),armR=(64,8,20),deck=(9,0))),(.56,k_(n1=(41,0,0),n2=(64,0,0),n3=(69,0,0),head=(52,0,0),jaw=(4,),slide=(.13,),up=(-.05,),lean=(0,.12),armL=(66,8,20),armR=(66,8,20),deck=(8,0))),(.70,k_(n1=(29,0,0),n2=(44,3,0),n3=(42,5,0),head=(30,6,6),jaw=(8,),slide=(.08,),lean=(0,.07),armL=(36,6,14),armR=(36,6,14))),(1,{})],alive(1,.3),False)
# Bigger Every Day: it takes one great bite, gulps it down, and rears up larger than it was
def gulp(u,v):
    alive(1,.3)(u,v);a=smooth(np.array(u),.52,.60)*(1-smooth(np.array(u),.88,.97));w=lambda d:sn((u-.52-d)*tau*3.4);v['n3']=v['n3']+[8*a*w(0),0,0];v['n2']=v['n2']+[6*a*w(.05),0,0];v['n1']=v['n1']+[4*a*w(.10),0,0];v['jaw']=v['jaw']+5*a*(1+w(.02));v['hook']=v['hook']+9*a*w(0);v['up']=v['up']+.02*a*w(.12);v['wave']=np.array([.05*a,(u-.52)*tau*3.4])
C['cast']=(1.95,[(0,{}),(.15,k_(n1=(-9,0,0),n2=(-16,0,5),n3=(-14,4,4),head=(6,4,8),jaw=(10,),slide=(-.07,),armL=(-16,18,0),armR=(-16,18,0))),(.29,k_(n1=(-19,0,0),n2=(-30,0,-5),n3=(-25,-4,-4),head=(-10,-4,-6),jaw=(46,),slide=(-.13,),lean=(0,-.08),up=(.06,),armL=(-36,30,0),armR=(-36,30,0))),(.385,k_(n1=(33,0,0),n2=(55,0,0),n3=(50,0,0),head=(16,0,0),jaw=(50,),slide=(.18,),lean=(0,.13),armL=(64,-4,34),armR=(64,-4,34),deck=(8,0))),(.42,k_(n1=(34,0,0),n2=(57,0,0),n3=(53,0,0),head=(26,0,8),jaw=(0,),hook=(-8,),slide=(.18,),lean=(0,.13),armL=(62,-6,40),armR=(62,-6,40),deck=(7,0))),(.48,k_(n1=(26,5,0),n2=(44,14,0),n3=(38,18,0),head=(16,24,20),jaw=(4,),hook=(-6,),slide=(.12,),armL=(50,-4,36),armR=(50,-4,36))),(.60,k_(n1=(-13,0,0),n2=(-6,0,0),n3=(-6,0,0),head=(-34,0,0),jaw=(12,),slide=(.0,),up=(.09,),armL=(-6,20,10),armR=(-6,20,10),deck=(-4,0))),(.80,k_(n1=(-17,0,0),n2=(-10,0,0),n3=(-9,0,0),head=(-24,0,0),jaw=(26,),up=(.17,),armL=(-16,54,-16),armR=(-16,54,-16),deck=(-6,0))),(.89,k_(n1=(-12,0,0),n2=(-7,0,0),n3=(-6,0,0),head=(-10,0,0),jaw=(12,),up=(.12,),armL=(-10,36,-8),armR=(-10,36,-8))),(1,{})],gulp,False)
C['hit']=(.5,[(0,{}),(.24,k_(n1=(-10,-5,4),n2=(-18,-13,9),n3=(-14,-18,8),head=(-14,-20,14),jaw=(26,),slide=(-.05,),lean=(.02,-.05),armL=(-20,20,0),armR=(16,10,14),deck=(-4,4))),(.56,k_(n1=(-3,-2,2),n2=(-5,-5,3),n3=(-4,-6,3),head=(-2,-6,4),jaw=(12,))),(1,{})],None,False)
C['hit2']=(.55,[(0,{}),(.27,k_(n1=(9,5,-5),n2=(20,12,-10),n3=(22,16,-8),head=(26,18,-14),jaw=(6,),slide=(-.04,),lean=(-.02,.02),armL=(24,-2,30),armR=(28,-2,34),deck=(4,-4))),(.57,k_(n1=(4,2,-2),n2=(8,5,-3),n3=(9,6,-3),head=(10,6,-4))),(1,{})],None,False)
C['salute']=(2.4,[(0,{}),(.30,k_(n1=(14,0,0),n2=(28,0,0),n3=(32,0,0),head=(38,0,0),jaw=(0,),armL=(34,-6,40),armR=(34,-6,40))),(.60,k_(n1=(15,0,0),n2=(29,0,0),n3=(33,0,0),head=(40,0,0),jaw=(0,),armL=(34,-6,42),armR=(34,-6,42))),(.84,k_(n1=(-3,0,0),n2=(-5,0,0),n3=(-4,0,0),head=(-4,0,0))),(1,{})],alive(2,.5),False)
def roar(u,v):alive(2,.4)(u,v);a=smooth(np.array(u),.24,.34)*(1-smooth(np.array(u),.72,.84));v['head']=v['head']+[1.8*a*sn(u*84),3.2*a*sn(u*52),2.4*a*sn(u*47)];v['jaw']=v['jaw']+2.5*a*sn(u*93);v['n3']=v['n3']+[1.6*a*sn(u*71),0,0]
C['display']=(2.9,[(0,{}),(.16,k_(n1=(8,0,0),n2=(16,0,0),n3=(16,0,0),head=(22,0,0),jaw=(0,),slide=(-.05,),armL=(24,-4,30),armR=(24,-4,30))),(.34,k_(n1=(-18,0,0),n2=(-14,0,0),n3=(-8,0,0),head=(-26,-8,0),jaw=(46,),up=(.17,),armL=(-16,56,-20),armR=(-16,56,-20),deck=(-6,0))),(.52,k_(n1=(-18,4,4),n2=(-14,10,4),n3=(-8,8,0),head=(-24,14,0),jaw=(48,),up=(.18,),armL=(-10,60,-24),armR=(-20,52,-16),deck=(-6,2))),(.70,k_(n1=(-17,-4,-4),n2=(-13,-10,-4),n3=(-7,-8,0),head=(-22,-12,0),jaw=(42,),up=(.16,),armL=(-20,50,-16),armR=(-10,58,-24),deck=(-6,-2))),(.86,k_(n1=(3,0,0),n2=(5,0,0),n3=(5,0,0),head=(8,0,0),jaw=(8,))),(1,{})],roar,False)
C['taunt']=(2.0,[(0,{}),(.20,k_(n1=(-9,0,0),n2=(-16,0,0),n3=(-14,0,0),head=(-4,0,0),jaw=(12,),slide=(-.07,),armL=(-20,24,0),armR=(-20,24,0))),(.36,k_(n1=(14,0,0),n2=(24,0,0),n3=(18,0,0),head=(0,-8,6),jaw=(46,),slide=(.10,),lean=(0,.06),armL=(56,14,10),armR=(56,14,10))),(.68,k_(n1=(14,0,0),n2=(24,0,0),n3=(18,0,0),head=(0,10,-6),jaw=(42,),slide=(.10,),lean=(0,.06),armL=(52,14,24),armR=(60,14,4))),(1,{})],roar,False)
C['watch']=(3.6,[(0,{}),(.20,k_(n1=(0,-8,0),n2=(-2,-22,3),n3=(-2,-32,2),head=(2,-46,8),turn=(-3,))),(.40,k_(n1=(0,-8,0),n2=(-4,-23,3),n3=(-4,-34,2),head=(-3,-48,-4),turn=(-3,))),(.62,k_(n1=(0,8,0),n2=(-2,22,-3),n3=(-2,32,-2),head=(2,46,-8),turn=(3,))),(.80,k_(n1=(0,8,0),n2=(-4,23,-3),n3=(-4,34,-2),head=(-3,48,4),turn=(3,))),(1,{})],alive(2),False)
# it rears, gives a long shudder, and goes down like a sack of grain
D={1:((64,92,102),(34,6,10)),2:((52,76,84),(14,20,16)),3:((50,72,82),(26,16,14))}[STAR];(d1,d2,d3),hd=D
fall=lambda k,o=0:dict(n1=(d1*k-o,12,6),n2=(d2*k-o,20,8),n3=(d3*k-o,24,6))
def shudder(u,v):a=smooth(np.array(u),.10,.18)*(1-smooth(np.array(u),.34,.44));v['n2']=v['n2']+[0,3.*a*sn(u*120),2*a*sn(u*97)];v['wave']=np.array([.04*a,u*70]);v['wind']=np.array([16*(1-u),u*14]);v['spin']=np.array([60*(1-(1-u)**3)])
C['death']=(2.0,[(0,{}),(.14,k_(n1=(-16,3,3),n2=(-14,8,6),n3=(-8,12,6),head=(-36,14,12),jaw=(46,),up=(.10,),armL=(-10,46,-10),armR=(-20,36,-10),deck=(-5,2))),(.30,k_(n1=(-14,-4,-4),n2=(-12,-10,-8),n3=(-6,-14,-8),head=(-24,-16,-14),jaw=(38,),up=(.12,),armL=(0,40,0),armR=(-10,46,-10),deck=(-5,-3))),(.47,dict(n1=(d1*.45,8,6),n2=(d2*.5,14,8),n3=(d3*.55,16,8),head=(50,18,14),jaw=(20,),up=(-.02,),slide=(.02,),armL=(30,20,20),armR=(30,20,20),deck=(3,4))),(.62,dict(**fall(1.),head=(hd[0],hd[1]+8,hd[2]),jaw=(26,),up=(-.08,),slide=(.02,),armL=(50,34,10),armR=(44,34,10),deck=(9,11))),(.70,dict(**fall(1.,6),head=(hd[0]-8,hd[1]+8,hd[2]+4),jaw=(16,),up=(-.06,),slide=(.02,),armL=(44,30,14),armR=(40,30,14),deck=(6,8))),(1,dict(**fall(1.01),head=(hd[0],hd[1]+10,hd[2]+6),jaw=(22,),hook=(6,),up=(-.09,),slide=(.02,),armL=(52,36,8),armR=(46,36,8),deck=(9,12)))],shudder,False)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    from move import write
    def one(n):T,k,e,l=C[n];T_[0]=T;return n,Mv.clip(T,k,e,l)
    todo=sys.argv[2].split(',') if len(sys.argv)>2 else list(C)
    with ProcessPoolExecutor(2,mp_context=mp.get_context('fork')) as ex:R=dict(ex.map(one,todo))
    for n,c in R.items():      # nothing may go through the floor
        NK=ns['NK'];low=min((X[b][1]-NK*.8,b) for G,X in c['frames'] for b in ['head']+[x for x in P.B if 'neck' in x]);chin=min((X['head']+G['head']@(ns['HS']*np.array([0,-.18,.36])))[1] for G,X in c['frames'])
        if low[0]<-.03 or chin<-.02:print(n,'low',round(low[0],3),low[1],'chin',round(chin,3))
    write(tag,C,R,J)
