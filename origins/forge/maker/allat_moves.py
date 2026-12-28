# How the Lion of Al-Lat moves: a statue that weighs fifteen tonnes, and the gazelle nobody may touch. python allat_moves.py STAR [clip,clip]
# He never bites: he pushes, stamps and bears down. She sleeps at one star, lies awake at two and stands at three; she gets up when he walks, and when he says no.
#   gz (out, up, forward)  gt (nod, turn, lean)  gn neck  gh head  gf forelegs (upper, lower: right then left)  gb hind legs (thigh, shank, foot: right then left), all in degrees against her body
#   col  the columns (lift, lean outwards, turn)
import sys,os,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from prowl import *
STAR=int(sys.argv[1]);tag=f'a{STAR}';I=json.load(open(tag+'.json'));Bn=json.load(open(tag+'-bones.json'));S_=np.sin;tau=2*np.pi;ease=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
class P_:pass
P=P_();P.B=Bn['order'];P.UP=Bn['up'];P.J={k:np.array(v) for k,v in I['joints'].items()};J=P.J
class Guardian(Prowler):
    BASE=dict(Prowler.BASE,gz=(0,0,0),gt=(0,0,0),gn=(0,0,0),gh=(0,0,0),gf=(0,0,0,0),gb=(0,0,0,0,0,0),col=(0,0,0))
    def solve(s,v):
        G,X=super().solve(v);put=lambda n,R:(X.__setitem__(n,X[s.UP[n]]+G[s.UP[n]]@(J[n]-J[s.UP[n]])),G.__setitem__(n,R));B=eu(v['gt']);G['gz']=B;X['gz']=J['gz']+v['gz'];nk=B@eu(v['gn']);put('gz_neck',nk);put('gz_head',B@eu(v['gh']))
        for k,S in enumerate('RL'):
            for i in (1,2):put(f'gzf_{S}_{i}',B@rx(v['gf'][k*2+i-1]))
            for i in (1,2,3):put(f'gzh_{S}_{i}',B@rx(v['gb'][k*3+i-1]))
            n=f'col_{S}'
            if n in J:m=-1 if S=='R' else 1;l,a,t=v['col'];G[n]=eu((0,t*m,0))@Rt.from_rotvec([0,0,-np.radians(a)*m]).as_matrix();X[n]=J[n]+np.array([m*.18*np.sin(np.radians(a)),l+.17*np.sin(np.radians(a)),0])
        return G,X
UPR=dict(gz=(0,0,0),gt=(0,0,0),gn=(0,0,0),gh=(4,0,0),gf=(0,0,0,0),gb=(0,0,0,0,0,0))
LIE=dict(gz=(0,-.318,0),gt=(0,-52,0),gf=(-78,96,-84,90),gb=(-58,36,-82,-60,34,-80))
SLEEP=dict(LIE,gn=(80,100,0),gh=(30,140,0));WAKE=dict(LIE,gn=(6,18,0),gh=(6,36,0))
REST={1:SLEEP,2:WAKE,3:UPR}[STAR];LOOK=dict(UPR,gn=(-6,0,0),gh=(-14,0,0))
Mv=Guardian(P,[dict(bones=[f'tail_{i}' for i in range(1,6)],tip=(0,.36,-1.56),k=[320,230,170,130,110],c=10,g=1.2,lim=[34,40,46,50,55],hit=[('hind_L_2','hind_L_3',.06),('hind_R_2','hind_R_3',.06)],r=.03)],dict(head=(-3,0,0),FR=(0,.02,0,0),FL=(0,-.03,0,0),HR=(0,-.05,0,0),HL=(0,.04,0,0),**REST))
def her(u,v,n=2):      # she breathes, and when she is awake she looks about
    w=S_(tau*u*n);v['gz']=v['gz']+[0,.003*w,0]
    if STAR==1:v['gn']=v['gn']+[-1.6*w,0,0];v['gh']=v['gh']+[-1.2*w,0,0]
    else:v['gn']=v['gn']+[1.5*w,0,0]
def float_(u,v,n=1,a=1.):v['col']=v['col']+[.012*a*(1+S_(tau*u*n)),0,0]
def breathe(n=1,a=1.):
    def f(u,v):w=S_(tau*u*n);v['hips']=v['hips']+[0,-.005*a*(1+w)*.5,0];v['spine']=v['spine']+[1.0*a*w,0,0];v['jaw']=v['jaw']+1.0*a*(1+w);her(u,v,n)
    return f
def sway(u,v):breathe(2)(u,v);v['turn']=v['turn']+[0,1.6*S_(tau*u*2),0];v['spine']=v['spine']+[0,-1.6*S_(tau*u*2),0]
def walk(u,v):
    duty=.66;st=.36
    for L,ph in (('HL',0),('FL',.22),('HR',.5),('FR',.72)):
        x=(u-ph)%1;y=np.zeros(4)
        if x<duty:q=x/duty;y[1]=st*(.5-q);y[3]=8*ease(q,.72,1)
        else:q=(x-duty)/(1-duty);e=q*q*(3-2*q);y[1]=st*(e-.5);y[2]=(.115 if L[0]=='F' else .085)*np.sin(np.pi*q)**1.2;y[3]=(26 if L[0]=='F' else 22)*np.sin(np.pi*min(1,q*1.15))*(1-q)
        v[L]=y
    v['hips']=np.array([.018*S_(tau*(u+.05)),-.022+.012*np.cos(2*tau*u),0]);v['turn']=np.array([.8*S_(2*tau*u),3*S_(tau*(u-.1)),2.8*S_(tau*(u+.02))]);v['spine']=np.array([1.2*S_(2*tau*u+1.),-5*S_(tau*(u-.1)),-4.2*S_(tau*(u+.02))]);v['head']=np.array([1+2.2*S_(2*tau*u+.6),-1.5*S_(tau*u),0])
    for k,q in UPR.items():v[k]=np.array(q,float)      # she trots between his paws, two steps to his one
    w=2*tau*u;v['gz']=v['gz']+[0,.016*abs(S_(w))-.004,.03];v['gt']=np.array([1.5*S_(2*w),0,0]);v['gn']=np.array([5*S_(2*w+.6)+4,0,0]);v['gh']=np.array([5,0,0]);a=26*S_(w);b=np.array([a,a+34*max(0,np.cos(w)),-a,-a+34*max(0,-np.cos(w))]);v['gf']=b;v['gb']=np.array([-a*.8,-a*.8-16*max(0,-np.cos(w)),-a*.8+26*max(0,-np.cos(w)),a*.8,a*.8-16*max(0,np.cos(w)),a*.8+26*max(0,np.cos(w))])
    v['col']=np.array([.085+.018*S_(2*tau*u),0,0])
K=lambda **k:k
C={}
C['idle']=(5.6,[(0,{}),(.30,K(head=(-4,-8,0),**({} if STAR==1 else dict(gh=(REST['gh'][0]-4,REST['gh'][1]+26,0))))),(.55,K(head=(-1,7,1),hips=(.008,0,0),**({} if STAR==1 else dict(gh=(REST['gh'][0]+4,REST['gh'][1]-34,0),gn=(REST['gn'][0],REST['gn'][1]-8,0))))),(.78,K(head=(-3,4,0))),(1,{})],lambda u,v:(sway(u,v),float_(u,v,2,.5)),True)
C['walk']=(1.2,[(0,{}),(1,{})],walk,True)
UPC=dict(col=(.05,0,0))
SW=lambda a,b:(1.15,[(0,{}),(.24,K(hips=(-.03*a,-.03,-.10),turn=(-3,0,0),spine=(-4,-9*a,-5*a),head=(-6,-10*a,-4*a),jaw=(3,),**{b:(.10,.04,.50,34)},**UPC)),(.34,K(hips=(-.03*a,-.01,-.04),turn=(-5,0,0),spine=(-5,-10*a,-6*a),head=(-5,-10*a,-5*a),jaw=(8,),**{b:(.12,.20,.66,8)},**UPC)),
   (.45,K(hips=(.0,-.07,.13),turn=(3,2*a,0),spine=(7,10*a,5*a),head=(9,7*a,3*a),jaw=(10,),col=(0,0,0),**{b:(-.02,.40,.0,-4)})),(.60,K(hips=(.0,-.07,.12),turn=(3,2*a,0),spine=(6,10*a,5*a),head=(8,7*a,3*a),jaw=(4,),**{b:(-.02,.40,.0,0)})),(.80,K(hips=(0,-.02,.03),spine=(1,3*a,0),head=(2,2*a,0),**{b:(0,.18,.10,16)})),(1,{})],her,False)
C['attack']=SW(1,'FR');C['attack2']=SW(-1,'FL')
C['attack3']=(1.1,[(0,{}),(.28,K(hips=(0,-.08,-.17),turn=(3,0,0),spine=(-3,0,0),head=(-10,0,0),HR=(0,-.05,0,0),**UPC)),(.44,K(hips=(0,-.09,.24),turn=(2,0,0),spine=(9,0,0),head=(38,0,0),FL=(0,.16,0,0),FR=(0,.10,0,0))),(.50,K(hips=(0,-.08,.27),turn=(2,0,0),spine=(8,0,0),head=(26,0,0),FL=(0,.16,0,0),FR=(0,.10,0,0))),(.66,K(hips=(0,-.05,.13),spine=(3,0,0),head=(4,0,0),FL=(0,.13,0,0),FR=(0,.08,0,0))),(.84,K(FL=(0,.05,.05,10),FR=(0,.05,0,0))),(1,{})],her,False)      # he puts his forehead to them and shoves
C['attack4']=(1.35,[(0,{}),(.18,K(hips=(0,-.12,-.10),turn=(4,0,0),spine=(6,0,0),head=(6,0,0))),(.38,K(hips=(0,-.03,-.14),turn=(-32,0,0),spine=(-12,0,0),head=(-18,0,0),jaw=(14,),FR=(.03,.18,.74,40),FL=(.03,.08,.68,46),col=(.10,0,0))),(.45,K(hips=(0,-.01,-.11),turn=(-34,0,0),spine=(-12,0,0),head=(-12,0,0),jaw=(18,),FR=(.03,.28,.80,24),FL=(.03,.20,.76,28),col=(.13,0,0))),
   (.55,K(hips=(0,-.09,.10),turn=(5,0,0),spine=(9,0,0),head=(12,0,0),jaw=(10,),FR=(.04,.26,0,0),FL=(.04,.20,0,0),col=(0,0,0),gz=np.add(REST['gz'],(0,.03,0)))),(.68,K(hips=(0,-.09,.08),turn=(3,0,0),spine=(7,0,0),head=(10,0,0),jaw=(4,),FR=(.04,.26,0,0),FL=(.04,.20,0,0))),(.86,K(FR=(0,.10,.05,10),FL=(0,.02,0,0))),(1,{})],her,False)
# No Blood Here: he plants himself, lifts his head and says it once. She gets up. Nothing that was coming arrives.
C['cast']=(1.9,[(0,{}),(.16,K(hips=(0,-.10,-.07),turn=(3,0,0),spine=(5,0,0),head=(20,0,0),FR=(.03,.05,.10,14),col=(.10,0,0),**dict(UPR,gz=(0,-.10,0),gf=(-30,30,-30,30),gb=(-22,14,-30,-22,14,-30)))),(.27,K(hips=(0,.0,-.06),turn=(-6,0,0),spine=(-7,0,0),head=(-16,0,0),jaw=(8,),FR=(.05,.12,.34,24),col=(.24,0,0),**LOOK)),(.36,K(hips=(0,-.06,.05),turn=(1,0,0),spine=(2,0,0),head=(-8,0,0),jaw=(27,),FR=(.05,.16,0,0),FL=(.04,.04,0,0),col=(0,0,0),**LOOK)),
   (.62,K(hips=(0,-.05,.04),turn=(0,0,0),spine=(0,0,0),head=(-13,0,0),jaw=(29,),FR=(.05,.16,0,0),FL=(.04,.04,0,0),**LOOK)),(.78,K(hips=(0,-.02,.02),head=(-4,0,0),jaw=(3,),FR=(.05,.16,0,0),FL=(.04,.04,0,0),**UPR)),(.90,K(FR=(.02,.08,.05,10))),(1,{})],None,False)
C['hit']=(.55,[(0,{}),(.24,K(hips=(.02,-.03,-.06),turn=(-2,-3,4),spine=(-3,-6,4),head=(-6,-14,8),jaw=(8,),col=(.02,2,0))),(.55,K(hips=(.01,-.02,-.02),spine=(-1,-2,1),head=(0,-4,2),jaw=(3,))),(1,{})],None,False)
C['hit2']=(.6,[(0,{}),(.28,K(hips=(-.02,-.06,-.04),turn=(3,3,-4),spine=(6,6,-4),head=(16,10,-6),col=(.02,2,0))),(.55,K(hips=(-.01,-.03,-.01),spine=(2,2,-1),head=(6,3,-2))),(1,{})],None,False)
C['salute']=(2.4,[(0,{}),(.32,K(hips=(0,-.03,-.10),turn=(9,0,0),spine=(9,0,0),head=(30,0,0),FR=(0,.16,0,0),FL=(-.0,-.12,.0,18),**dict(UPR,gn=(38,0,0),gh=(52,0,0),gt=(8,0,0),gz=(0,-.02,0)))),(.62,K(hips=(0,-.03,-.10),turn=(9,0,0),spine=(9,0,0),head=(32,0,0),FR=(0,.16,0,0),FL=(-.0,-.12,.0,18),**dict(UPR,gn=(38,0,0),gh=(54,0,0),gt=(8,0,0),gz=(0,-.02,0)))),(.84,K(head=(-7,0,0),FR=(0,.06,.03,6))),(1,{})],None,False)
C['display']=(3.0,[(0,{}),(.14,K(hips=(0,-.10,-.06),turn=(3,0,0),head=(10,0,0))),(.32,K(hips=(0,-.02,-.16),turn=(-30,0,0),spine=(-12,0,0),head=(-26,0,0),jaw=(24,),FR=(.03,.12,.70,46),FL=(.03,.02,.62,50),col=(.16,0,0),**LOOK)),(.56,K(hips=(0,-.02,-.16),turn=(-31,-3,0),spine=(-12,0,0),head=(-28,-6,0),jaw=(27,),FR=(.03,.12,.68,48),FL=(.03,.12,.72,34),col=(.18,0,0),**LOOK)),(.70,K(hips=(0,-.09,.04),turn=(3,0,0),spine=(6,0,0),head=(6,0,0),jaw=(6,),FR=(.03,.10,0,0),FL=(.03,.06,0,0),col=(0,0,0),**LOOK)),(.86,K(head=(-7,0,0),FR=(0,.05,.03,8))),(1,{})],None,False)
def roar(u,v):a=ease(u,.24,.34)*(1-ease(u,.72,.84));v['head']=v['head']+[1.0*a*S_(u*80),.8*a*S_(u*63),0];v['jaw']=v['jaw']+1.4*a*S_(u*90);her(u,v)
C['taunt']=(2.0,[(0,{}),(.18,K(hips=(0,-.04,-.05),spine=(-3,0,0),head=(-14,0,0),jaw=(2,),FR=(.02,.06,.22,22),**UPC)),(.32,K(hips=(0,-.05,.05),turn=(1,0,0),spine=(5,0,0),head=(6,-7,0),jaw=(27,),FR=(.03,.14,0,0))),(.68,K(hips=(0,-.05,.05),turn=(1,0,0),spine=(5,0,0),head=(4,9,0),jaw=(26,),FR=(.03,.14,0,0))),(.84,K(head=(2,2,0),jaw=(3,),FR=(.01,.07,.04,8))),(1,{})],roar,False)
C['watch']=(3.5,[(0,{}),(.20,K(spine=(0,-9,0),head=(-4,-38,2),**({} if STAR==1 else dict(gh=(REST['gh'][0],-40,0),gn=(REST['gn'][0],-20,0))))),(.40,K(spine=(0,-9,0),head=(-6,-40,2),**({} if STAR==1 else dict(gh=(REST['gh'][0],-42,0),gn=(REST['gn'][0],-20,0))))),(.62,K(spine=(0,9,0),head=(-4,38,-2),**({} if STAR==1 else dict(gh=(REST['gh'][0],44,0),gn=(REST['gn'][0],22,0))))),(.80,K(spine=(0,9,0),head=(-2,38,-2),**({} if STAR==1 else dict(gh=(REST['gh'][0],44,0),gn=(REST['gn'][0],22,0))))),(1,{})],breathe(1),False)
# he lets himself down slowly, she steps out from under him, turns, and lies down by his head; at three stars the columns fall outward
G1=dict(UPR,gz=(.03,.10,.24),gf=(-34,10,-30,14),gb=(20,20,30,20,20,30));G2=dict(UPR,gz=(.10,0,.46),gt=(0,60,0));G3=dict(LIE,gz=(.16,-.318,.50),gt=(0,115,0),gn=(40,40,0),gh=(52,70,0))
C['death']=(2.1,[(0,{}),(.12,K(hips=(0,-.03,-.08),turn=(-4,3,2),spine=(-7,5,3),head=(-20,8,5),jaw=(18,),FR=(.02,.06,.10,14),col=(.03,3,0),**UPR)),(.30,K(hips=(0,-.20,.0),turn=(9,1,1),spine=(8,2,2),head=(12,3,3),jaw=(8,),FR=(.02,.16,0,0),FL=(.02,.06,0,20),HR=(.02,.02,0,0),HL=(.02,.08,0,0),col=(0,14,0),**G1)),(.44,K(hips=(0,-.26,.0),turn=(5,0,0),spine=(2,0,0),head=(-4,-3,0),jaw=(12,),FR=(.03,.26,0,0),FL=(.03,.14,0,0),HR=(.03,.08,0,0),HL=(.03,.14,0,0),col=(0,46,0),**G2)),
   (.58,K(hips=(0,-.46,.02),turn=(3,0,-2),spine=(5,0,-2),head=(10,-4,-3),jaw=(8,),FR=(.05,.42,0,0),FL=(.05,.34,0,0),HR=(.08,.20,0,0),HL=(.08,.26,0,0),col=(0,86,0),**G2)),(.72,K(hips=(0,-.505,.02),turn=(2,0,-3),spine=(6,0,-3),head=(24,-6,-6),jaw=(4,),FR=(.05,.46,0,0),FL=(.05,.38,0,0),HR=(.08,.22,0,0),HL=(.08,.28,0,0),col=(0,83,0),**G3)),(1,K(hips=(0,-.51,.02),turn=(2,0,-3),spine=(8,0,-3),head=(30,-7,-8),jaw=(2,),FR=(.05,.46,0,0),FL=(.05,.38,0,0),HR=(.08,.22,0,0),HL=(.08,.28,0,0),col=(0,86,0),**G3))],None,False)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    def one(n):T,k,e,l=C[n];return n,Mv.clip(T,k,e,l)
    with ProcessPoolExecutor(int(os.environ.get('N','3')),mp_context=mp.get_context('fork')) as ex:write(tag,C,dict(ex.map(one,sys.argv[2].split(',') if len(sys.argv)>2 else list(C))),J)
