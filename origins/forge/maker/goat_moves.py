# How the Goat in the Thicket moves: python goat_moves.py STAR [clip,clip]. He goes on his hind legs and takes his tree with him, planting it like a staff.
#   tree (x, y, z, nod, turn, lean)  the trunk, from its root      FR FL  a forefoot from its place on the trunk (out, forward, lift, heel up)     hold (R, L)  1 on the trunk, 0 with the chest
import sys,os,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from cattle_moves import *
STAR=int(sys.argv[1]);tag=f'g{STAR}';I=json.load(open(tag+'.json'));Bn=json.load(open(tag+'-bones.json'))
class P_:pass
P=P_();P.B=Bn['order'];P.UP=Bn['up'];P.J={k:np.array(v) for k,v in I['joints'].items()}
class Goat(Prowler):
    BASE={**Prowler.BASE,'tree':(0,0,0,0,0,0),'hold':(1,1)}
    def solve(s,v):
        J=s.J;G={'root':np.eye(3)};X={'root':np.zeros(3)};at=lambda n:X[s.UP[n]]+G[s.UP[n]]@(J[n]-J[s.UP[n]])
        def put(n,R):X[n]=at(n);G[n]=R
        t=v['tree'];Tr=eu(t[3:]);X['tree_1']=J['tree_1']+t[:3];G['tree_1']=Tr
        H=eu(v['turn']);G['hips']=H;X['hips']=J['hips']+v['hips'];sp=eu(v['spine'])
        for n,k in (('spine_01',.3),('spine_02',.65),('chest',1.)):put(n,H@part(sp,k))
        C=G['chest'];hd=eu(v['head']);put('neck',between(C,hd,.5));put('head',hd);put('jaw',hd@rx(float(v['jaw'][0])));gr=float(v['grip'][0])
        for S,m,hi in (('R',-1,0),('L',1,1)):
            for leg in 'FH':
                fore=leg=='F';B=[f'fore_{S}_{i}' for i in range(5)] if fore else [None]+[f'hind_{S}_{i}' for i in (1,2,3,4)];a,b,c,d=[J[q] for q in B[1:]];f=v[leg+S];R0=C if fore else H;o=np.array([f[0]*m,f[2],f[1]]);k=float(np.clip(v['hold'][hi],0,1)) if fore else gr
                Rb=between(R0,Tr if fore else np.eye(3),k);aim=X['tree_1']+Tr@(d+o-J['tree_1']) if fore else d+o;up='chest' if fore else 'hips';ride=X[up]+R0@(d+o-J[up]);T=aim*k+ride*(1-k)
                if fore:X[B[0]]=at(B[0]);q=C@(a-J[B[0]]);w=T-X[B[0]];w0=C@(d-J[B[0]]);G[B[0]]=part(least(w0,w),.30)@C;A=X[B[0]]+G[B[0]]@(a-J[B[0]])
                else:A=X['hips']+H@(a-J['hips'])
                heel=f[3]+(0 if fore else np.clip(-((T-A)[2]-(d-a)[2]),-.04,1)*60*k);Rm=Rb@rx(heel);u0,f0=b-a,c-b;la,lb=np.linalg.norm(u0),np.linalg.norm(f0)
                for _ in range(3):
                    W=T-Rm@(d-c)-A;l=np.linalg.norm(W)
                    if l<=(la+lb)*.992 or k<.5:break
                    heel+=min(26,(l-(la+lb)*.99)*260)*(1 if not fore else -1);Rm=Rb@rx(heel)
                W=T-Rm@(d-c)-A;l=np.linalg.norm(W);r=np.clip(l,abs(la-lb)+.03,(la+lb)*.995);n=n_(W);W=n*r;n0=n_(c-a);q0=n_(u0-n0*(u0@n0));qw=R0@q0;q=n_(qw-n*(qw@n));x=(r*r+la*la-lb*lb)/(2*r);y=np.sqrt(max(0,la*la-x*x));e=n*x+q*y;h0,h1=np.cross(q0,n0),np.cross(q,n)
                G[B[1]]=carry(u0,h0,e,h1);G[B[2]]=carry(f0,h0,W-e,h1);X[B[1]]=A;X[B[2]]=A+e;X[B[3]]=A+W;G[B[3]]=Rm;X[B[4]]=A+W+Rm@(d-c);G[B[4]]=between(Rb,Rm,np.clip(f[2]*4,0,.85)*k)
        for n in s.kids:
            if n not in G:put(n,G[s.UP[n]])
        s.want=v['tail'];return G,X
J=P.J;A_=lambda b,v:tuple(J[b]+np.array(v));LAST='tree_3'
ch=[dict(bones=['tail_1','tail_2'],tip=A_('tail_2',(0,.08,-.10)),k=[380,300],c=9,g=.5,lim=[26,34]),dict(bones=['beard_1','beard_2'],tip=A_('beard_2',(0,-.12,.01)),k=[330,230],c=9,g=5,lim=[24,34]),
    dict(bones=['tree_2','tree_3'],tip=A_('tree_3',(0,.34,0)),k=[1500,950],c=13,g=0,lim=[7,11])]
if STAR==3:ch+=[dict(bones=['bough_1','bough_2','bough_3'],tip=tuple(Bn['bow'][-1]),k=[1300,900,620],c=10,g=0,lim=[6,9,12])]+[dict(bones=[f'flame_{i}'],tip=A_(f'flame_{i}',(0,-.16,-.18)),k=190,c=7,g=1.5,lim=34) for i in (1,2,3)]
M=Goat(P,ch,dict(HR=(0,-.075,0,0),HL=(0,.12,0,0),head=(-2,0,0)))
S_=np.sin
def breathe(n=1,a=1.):
    def f(u,v):w=S_(tau*u*n);v['hips']=v['hips']+[0,-.005*a*(1+w)*.5,0];v['spine']=v['spine']+[-1.1*a*w,0,0];v['jaw']=v['jaw']+.8*a*(1+w);v['head']=v['head']+[1.2*a*S_(tau*u*n-.7),0,0]
    return f
def sway(u,v):
    breathe(2)(u,v);w=S_(tau*u);v['hips']=v['hips']+[.012*w,0,0];v['turn']=v['turn']+[0,1.5*w,1.2*w];v['tree']=v['tree']+[0,0,0,.7*S_(tau*u*2),0,.9*S_(tau*u-.6)]
C={}
# he looks about him, and crops a leaf
def crop(u,v):a=smooth_(u,.50,.56)*(1-smooth_(u,.80,.86));v['jaw']=v['jaw']+a*(4+4*S_(u*150))
C['idle']=(5.2,[(0,{}),(.16,dict(head=(-4,-16,-2))),(.30,dict(head=(-3,-14,-2))),(.44,dict(head=(3,12,2),hips=(.006,.0,.020),spine=(3,0,0),jaw=(3,))),(.50,dict(head=(5,14,4),hips=(.006,.0,.030),spine=(4,0,0),jaw=(12,))),(.56,dict(head=(0,12,-2),hips=(0,0,0),jaw=(0,),spine=(-1,0,0))),(.80,dict(head=(-6,2,0),jaw=(0,))),(1,{})],lambda u,v:(sway(u,v),crop(u,v)),True)
# one stride: the tree is lifted, swung forward and set down, and his hind legs step up to it. Everything stands still in the world while it is down
D=.46
def walk(u,v):
    def leg(x,duty):
        if x<duty:return D*(.5-x/duty),0.,0.
        q=(x-duty)/(1-duty);e=q*q*(3-2*q);return D*(e-.5),S_(np.pi*q),q
    z,h,q=leg((u-.02)%1,.62);v['tree']=np.array([.018*S_(tau*u),.105*h,z*.92+.06,-6*h+1.5,0,-3.5*S_(tau*u)])
    for L,ph in (('HL',.30),('HR',.80)):z,h,q=leg((u-ph)%1,.60);v[L]=np.array([0,z+.02,.115*h**1.1,34*h*(1-.7*q)])
    v['hips']=np.array([.022*S_(tau*(u+.12)),-.012+.020*np.cos(2*tau*(u-.05)),.018*S_(tau*u*2)]);v['turn']=np.array([3+1.6*S_(2*tau*u),5*S_(tau*(u-.05)),3.4*S_(tau*(u+.12))]);v['spine']=np.array([2+1.5*S_(2*tau*u+1),-7*S_(tau*(u-.05)),-4*S_(tau*(u+.12))]);v['head']=np.array([-1+3.*S_(2*tau*u+.8),-2*S_(tau*u),1.5*S_(tau*u)])
C['walk']=(1.0,[(0,{}),(1,{})],walk,True)
# he shakes the tree and its leaves fly: to one side, then the other
shake=lambda a:(1.05,[(0,{}),(.20,dict(hips=(0,-.02,-.050),turn=(-3,4*a,0),spine=(-7,9*a,3*a),head=(-10,-9,6*a),tree=(0,0,0,-8,8*a,7*a))),(.33,dict(hips=(0,-.03,-.055),turn=(-3,4*a,0),spine=(-8,9*a,3*a),head=(-12,-9,6*a),tree=(0,0,0,-9,9*a,8*a))),
    (.45,dict(hips=(0,-.02,.085),turn=(4,-3*a,0),spine=(9,-8*a,-3*a),head=(9,-8*a,-5*a),jaw=(9,),tree=(0,0,0,15,-7*a,-6*a))),(.56,dict(hips=(0,-.01,.030),turn=(1,0,0),spine=(2,0,0),head=(1,0,0),jaw=(4,),tree=(0,0,0,-4,2*a,2*a))),(.68,dict(hips=(0,0,.02),spine=(2,0,0),tree=(0,0,0,4,-1*a,-1*a))),(1,{})],None,False)
C['attack']=shake(1);C['attack2']=shake(-1)
# his horns against the trunk
C['attack3']=(1.1,[(0,{}),(.24,dict(hips=(0,-.01,-.04),turn=(-2,0,0),spine=(-7,0,0),head=(-20,-6,0),tree=(0,0,0,-8,0,0),jaw=(3,))),(.36,dict(hips=(0,-.01,-.045),turn=(-2,0,0),spine=(-8,0,0),head=(-22,-6,0),tree=(0,0,0,-9,0,0))),(.47,dict(hips=(0,-.045,.045),turn=(5,3,0),spine=(11,6,0),head=(44,10,0),tree=(0,0,.0,12,0,-6))),(.56,dict(hips=(0,-.03,.02),turn=(2,2,0),spine=(5,4,0),head=(26,7,0),tree=(0,0,0,-3,0,2))),(.68,dict(spine=(1,0,0),head=(-4,0,3),tree=(0,0,0,2,0,-1))),(1,{})],None,False)
# he lifts the whole tree and stamps it down
C['attack4']=(1.25,[(0,{}),(.16,dict(hips=(0,-.055,-.01),turn=(4,0,0),spine=(6,0,0),head=(8,0,0))),(.38,dict(hips=(0,.025,-.02),turn=(-4,0,0),spine=(-8,0,0),head=(-16,0,0),jaw=(12,),tree=(0,.24,-.02,-10,0,0),HR=(0,-.075,0,8),HL=(0,.12,0,8))),(.46,dict(hips=(0,.028,-.02),turn=(-4,0,0),spine=(-8,0,0),head=(-17,0,0),jaw=(13,),tree=(0,.255,-.02,-11,0,0),HR=(0,-.075,0,8),HL=(0,.12,0,8))),(.54,dict(hips=(0,-.075,.05),turn=(6,0,0),spine=(9,0,0),head=(12,0,0),jaw=(3,),tree=(0,.0,.05,4,0,0),HR=(0,-.075,0,0),HL=(0,.12,0,0))),(.64,dict(hips=(0,-.05,.04),spine=(5,0,0),head=(4,0,0),tree=(0,0,.05,-2,0,0))),(.84,dict(tree=(0,.05,.02,-2,0,0),hips=(0,-.0,.01))),(1,{})],None,False)
# Golden Leaves: he gathers the tree to him, climbs up it to his full height, and opens it over everyone. The light goes out at one second
def ring(u,v):a=smooth_(u,.44,.52)*(1-smooth_(u,.70,.88));v['tree']=v['tree']+[0,0,0,1.6*a*S_(u*88),0,2.2*a*S_(u*71)];v['jaw']=v['jaw']+3*a*S_(u*97)
C['cast']=(1.9,[(0,{}),(.17,dict(hips=(0,-.085,-.03),turn=(8,0,0),spine=(12,0,0),head=(20,-14,0),tree=(0,0,.02,-7,0,0),HR=(.02,-.075,0,0),HL=(.02,.12,0,0))),(.36,dict(hips=(0,-.090,-.03),turn=(8,0,0),spine=(13,0,0),head=(23,-15,0),tree=(0,0,.02,-8,0,0),HR=(.02,-.075,0,0),HL=(.02,.12,0,0))),(.50,dict(hips=(0,.035,.01),turn=(-6,0,0),spine=(-11,0,0),head=(-34,0,0),jaw=(17,),tree=(0,0,.04,7,0,0),HR=(.02,-.075,0,12),HL=(.02,.12,0,10))),(.70,dict(hips=(0,.032,.01),turn=(-6,0,0),spine=(-11,0,0),head=(-32,0,0),jaw=(15,),tree=(0,0,.04,6,0,0),HR=(.02,-.075,0,12),HL=(.02,.12,0,10))),(.86,dict(head=(-8,0,0),jaw=(3,),tree=(0,0,.01,0,0,0))),(1,{})],ring,False)
C['hit']=(.5,[(0,{}),(.24,dict(hips=(.02,-.03,-.05),turn=(-5,-6,4),spine=(-9,-9,5),head=(-16,-20,10),jaw=(12,),tree=(0,0,0,-7,0,5))),(.55,dict(hips=(.01,-.01,-.01),spine=(1,-3,1),head=(3,-6,3),jaw=(4,),tree=(0,0,0,2,0,-1))),(1,{})],None,False)
C['hit2']=(.55,[(0,{}),(.28,dict(hips=(-.02,-.05,-.02),turn=(4,5,-4),spine=(9,8,-5),head=(24,14,-8),jaw=(5,),tree=(0,0,0,5,0,-6))),(.55,dict(hips=(-.01,-.02,0),spine=(3,3,-1),head=(8,5,-3),tree=(0,0,0,-1,0,2))),(1,{})],None,False)
C['salute']=(2.2,[(0,{}),(.32,dict(hips=(0,-.05,-.02),turn=(6,0,0),spine=(9,0,0),head=(34,0,0),tree=(0,0,0,7,0,0))),(.60,dict(hips=(0,-.05,-.02),turn=(6,0,0),spine=(9,0,0),head=(37,0,0),tree=(0,0,0,8,0,0))),(.82,dict(head=(-9,0,0),tree=(0,0,0,-2,0,0))),(1,{})],None,False)
# he lets go of the tree with one foot, then the other, and calls
bel=lambda u,v:(lambda a:(v.__setitem__('head',v['head']+[1.6*a*S_(u*90),0,0]),v.__setitem__('jaw',v['jaw']+3.*a*S_(u*104))))(smooth_(u,.26,.34)*(1-smooth_(u,.66,.76)))
C['display']=(2.8,[(0,{}),(.12,dict(hips=(0,-.06,0),spine=(6,0,0),head=(10,0,0))),(.30,dict(hips=(0,.030,-.01),turn=(-5,-5,0),spine=(-10,-7,0),head=(-26,-6,0),jaw=(15,),hold=(1,0),FL=(.10,.02,.20,-26),HR=(0,-.075,0,10),HL=(0,.12,0,9),tree=(0,0,0,3,-4,-3))),(.44,dict(turn=(-5,-5,0),spine=(-10,-7,0),head=(-27,-6,0),jaw=(15,),hold=(1,0),FL=(.12,.0,.26,-40))),(.54,dict(turn=(-5,0,0),spine=(-10,0,0),head=(-24,0,0),hold=(1,1),FL=(0,0,0,0),FR=(0,0,0,0),jaw=(8,))),(.68,dict(hips=(0,.030,-.01),turn=(-5,5,0),spine=(-10,7,0),head=(-26,6,0),jaw=(15,),hold=(0,1),FR=(.12,.0,.26,-40),HR=(0,-.075,0,10),HL=(0,.12,0,9),tree=(0,0,0,3,4,3))),(.84,dict(hips=(0,-.02,.01),spine=(3,0,0),head=(4,0,0),jaw=(2,),hold=(1,1),FR=(0,0,0,0),tree=(0,0,0,-2,0,0))),(1,{})],bel,False)
tap=lambda t:[(t,dict(tree=(0,.11,0,-4,0,0),hips=(0,.012,0),head=(-8,0,0))),(t+.075,dict(tree=(0,0,.0,2,0,0),hips=(0,-.03,.01),head=(6,0,0))),(t+.13,dict(tree=(0,0,0,0,0,0),hips=(0,-.01,0),head=(0,0,0)))]
C['taunt']=(2.0,[(0,{})]+tap(.12)+tap(.33)+[(.58,dict(head=(-14,0,0),jaw=(14,),spine=(-7,0,0),tree=(0,0,0,-3,0,0))),(.76,dict(head=(-12,0,0),jaw=(12,),spine=(-6,0,0))),(1,{})],None,False)
C['watch']=(3.3,[(0,{}),(.20,dict(spine=(0,-9,0),head=(-6,-38,-4),hips=(-.01,0,0))),(.40,dict(spine=(0,-9,0),head=(-8,-40,-4),hips=(-.01,0,0))),(.62,dict(spine=(0,9,0),head=(-6,36,4),hips=(.01,0,0))),(.80,dict(spine=(0,9,0),head=(-4,36,4),hips=(.01,0,0))),(1,{})],breathe(1),False)
# he slips down the trunk to his haunches, and goes over on his side with the tree beside him
C['death']=(2.0,[(0,{}),(.12,dict(hips=(0,-.02,-.05),turn=(-6,0,3),spine=(-11,4,3),head=(-28,8,8),jaw=(16,),tree=(0,0,0,-7,0,4))),(.32,dict(hips=(0,-.20,-.03),turn=(6,0,2),spine=(9,0,0),head=(22,0,4),jaw=(6,),tree=(0,0,0,4,0,-2),FR=(0,-.04,-.10,0),FL=(0,-.03,-.06,0))),(.44,dict(hips=(0,-.24,-.04),turn=(8,0,0),spine=(8,0,0),head=(4,0,0),jaw=(12,),tree=(0,0,0,2,0,0),FR=(0,-.05,-.12,0),FL=(0,-.04,-.08,0),hold=(1,1),grip=(1,))),
    (.58,dict(hips=(-.12,-.33,-.05),turn=(4,0,-34),spine=(5,0,-10),head=(16,0,-34),tree=(-.02,0,.03,4,0,-30),hold=(.5,.5),grip=(.5,),FR=(0,-.06,-.12,0),FL=(0,-.05,-.10,0))),(.72,dict(hips=(-.30,-.505,-.06),turn=(0,0,-86),spine=(3,0,-3),head=(10,0,-86),jaw=(8,),tree=(-.03,.05,.09,3,0,-79),hold=(0,0),grip=(0,),FR=(0,-.08,-.16,0),FL=(0,-.03,-.10,10))),(.78,dict(hips=(-.30,-.485,-.06),turn=(0,0,-84),head=(8,0,-82),tree=(-.03,.05,.09,3,0,-76),hold=(0,0),grip=(0,))),(1,dict(hips=(-.30,-.510,-.06),turn=(0,0,-87),spine=(3,0,-3),head=(12,0,-88),jaw=(6,),tree=(-.03,.05,.09,3,0,-80),hold=(0,0),grip=(0,),FR=(0,-.08,-.17,0),FL=(0,-.03,-.12,12)))],None,False)
if __name__=='__main__':write(tag,C,run(M,C,sys.argv[2].split(',') if len(sys.argv)>2 else None),P.J,slide=['tree_1'])
