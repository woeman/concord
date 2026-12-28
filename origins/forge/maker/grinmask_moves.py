# How the Grinning Mask moves: python grinmask_moves.py STAR [clip,clip]. Everything it does, it does laughing: the jaw claps, the pieces rattle,
# the cloth is thrown about by it. One star floats over its sheet, two has arms in a shroud and no feet, three rocks on a heap of purple cloth.
import sys,os,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from move import *
STAR=int(sys.argv[1]);tag=f'm{STAR}';P=figure(tag);J=P.J;tau=2*np.pi;S_,C_=np.sin,np.cos;ss=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));bell=lambda u,a,b,c,d:ss(u,a,b)*(1-ss(u,c,d));C={};fr=lambda x:np.modf(x)[0]
SH=[b for b in P.B if b.startswith('sheet_')];MK=[b for b in P.B if b.startswith('mask_')];EN=sorted({b[:-2] for b in P.B if b.startswith('end_')});FL=[b for b in P.B if b.startswith('flame_')]
rv=lambda a,d:Rt.from_rotvec(np.asarray(a,float)*np.radians(d)).as_matrix()
if STAR==2:
    for s,m in (('L',1),('R',-1)):
        for n,p,u in (('leg_%s_01',(.1*m,.9,0),'hips'),('leg_%s_02',(.1*m,.5,.02),'leg_%s_01'),('leg_%s_03',(.1*m,.08,0),'leg_%s_02'),('toe_%s',(.1*m,.02,.12),'leg_%s_03')):J[n%s]=np.array(p,float);P.UP[n%s]=u%s if '%' in u else u
class Mask(Mover):      # amp, wave: how high the sheet ripples and how far the ripple has run; lag: where the sheet is; cup: its edges up; flat: it lies on the floor. apart: how far the broken piece stands off; fall: the mask drops in its pieces
    BASE=dict(hips=(0,0,0),turn=(0,0,0),head=(0,0,0),jaw=(0,),amp=(1,),wave=(0,),lag=(0,0,0),cup=(0,),flat=(0,),roll=(0,),apart=(0,),fall=(0,))
    def __init__(s,P,chains=(),stand={}):s.P=P;s.J=P.J;s.UP=P.UP;s.chains=[];s.stand={**s.BASE,**stand}
    def solve(s,v):
        J=s.J;G={'root':np.eye(3)};X={'root':np.zeros(3)};R=eu(v['turn']);G['hips']=R;X['hips']=J['hips']+v['hips'];f=float(v['fall'][0]);G['head']=R@eu(v['head']);X['head']=X['hips']+R@(J['head']-J['hips']);ap=float(v['apart'][0])
        G['jaw']=G['head']@eu((float(v['jaw'][0]),0,0));X['jaw']=X['head']+G['head']@(J['jaw']-J['head']);G['shard']=G['head']@rv([.15,.6,-.55],22*ap);X['shard']=X['head']+G['head']@(J['shard']-J['head']+np.array([.13,.035,.02])*ap)
        if f:
            for b,to,r,d in (('shard',(.52,.09,.30),(-80,30,-30),.10),('jaw',(-.16,.10,.62),(-58,-24,14),.05)):
                k=np.clip((f-d)/(1-d),0,1)**1.6;X[b]=X[b]*(1-k)+np.array(to)*k;X[b][1]=max(X[b][1],to[1]);G[b]=between(G[b],eu(r),k)
        w=tau*float(v['wave'][0]);a=float(v['amp'][0])*.045;L=v['lag'];fl=float(v['flat'][0]);cu=float(v['cup'][0])
        h=lambda x,z:a*(S_(w-x*3.6+z*1.2)+.6*S_(2*w+x*2.1-z*4.4+1.))+cu*(.55*x*x+.35*z*z)
        for b in SH:
            p=J[b];x,z=p[0],p[2];y=h(x,z);e=.05;dx,dz=(h(x+e,z)-h(x-e,z))/(2*e),(h(x,z+e)-h(x,z-e))/(2*e);q=np.array([x,p[1]+y,z]);pv=np.array([0,p[1],0]);Rr=eu((0,0,float(v['roll'][0])));q=pv+Rr@(q-pv);q=q+L;q[0]*=1+.12*fl;q[1]=q[1]*(1-fl)+(.055+.02*S_(x*9+z*7))*fl;X[b]=np.array([q[0],max(q[1],.04),q[2]]);G[b]=Rr@Rt.from_rotvec([-np.arctan(dz)*(1-fl),0,np.arctan(dx)*(1-fl)]).as_matrix()
        return G,X
class Ghost(Mover):
    BASE={**Mover.BASE,'sink':(0,),'wv':(0,)}
    def solve(s,v):
        k=float(v['sink'][0]);v=dict(v);v['grip']=np.array([0.]);v['hips']=v['hips']-np.array([0,.80,0])*k;G,X=super().solve(v)
        if k:X['head']=X['head'].copy();X['head'][1]=max(X['head'][1],.36)
        X['jaw']=X['head']+G['head']@(J['jaw']-J['head']);G['jaw']=G['head']@eu((float(v['jaw'][0]),0,0));return G,X
class Crowd(Mover):      # laugh: how hard the small ones shake, beat counts it; pop: they start out of their places; drop: they fall; wild: how far the ends of the cloth lash; lick: the flames
    BASE=dict(hips=(0,0,0),turn=(0,0,0),spine=(0,0,0),head=(0,0,0),up=(0,),jaw=(0,),laugh=(.6,),beat=(0,),pop=(0,),drop=(0,),wild=(1,),wave=(0,),curl=(0,),lick=(1,))
    def __init__(s,P,chains=(),stand={}):s.P=P;s.J=P.J;s.UP=P.UP;s.chains=[];s.stand={**s.BASE,**stand}
    def solve(s,v):
        J=s.J;G={'root':np.eye(3)};X={'root':np.zeros(3)};at=lambda n:X[s.UP[n]]+G[s.UP[n]]@(J[n]-J[s.UP[n]])
        G['hips']=eu(v['turn']);X['hips']=J['hips']+v['hips'];X['spine']=at('spine');G['spine']=G['hips']@eu(v['spine']);X['head']=at('head')+[0,float(v['up'][0]),0];G['head']=G['spine']@eu(v['head']);X['jaw']=at('jaw');G['jaw']=G['head']@eu((float(v['jaw'][0]),0,0))
        lg,b,pp,dr=[float(v[k][0]) for k in ('laugh','beat','pop','drop')];w=tau*float(v['wave'][0]);wd=float(v['wild'][0]);cu=float(v['curl'][0]);li=float(v['lick'][0]);C0=J['head']+[0,.60,.05]
        for i,n in enumerate(MK):
            p=fr(i*.618);o=n_(J[n]-C0);a=n_(np.cross([0,1.,.02],o));k=pp*(.55+.45*S_(tau*(b+p)));G[n]=G['head']@rv(a,-lg*5.5*S_(tau*(b+p)))@rv(o,lg*3.5*S_(tau*(b+p*2)+1));X[n]=X['head']+G['head']@(J[n]-J['head']+o*(.20*k+.012*lg*S_(tau*(b+p))))
            f=np.clip(dr*1.7-.7*p,0,1)
            if f:
                h=n_(o*[1,0,1]+[1e-3,0,.02]);e=np.array([h[0]*(1.05+.45*p),.16,h[2]*(.95+.45*fr(p*3))]);y0=X[n][1];X[n]=X[n]*(1-f)+e*f;X[n][1]=y0*(1-f*f)+.16*f*f+.14*abs(S_(np.pi*2*f))*(1-f);G[n]=eu((-70*f*(1 if i%3 else -.6),0,40*f*(p-.5)))@G[n]
        for i,n in enumerate(EN):
            p=i*.37;o=n_(J[n+'_2']*[1,0,1]);a=n_(np.cross([0,1.,0],o));R=np.eye(3)
            for j in range(3):b_=f'{n}_{j}';R=R@rv(a,(7+6*j)*wd*.5*S_(w+p*tau-j*.9)-cu*(10+9*j))@rv([0,1.,0],(6+5*j)*wd*.6*C_(w*1+p*9-j*.8));G[b_]=R;X[b_]=J[b_]+v['hips']*[.6,.3,.6] if j==0 else X[f'{n}_{j-1}']+G[f'{n}_{j-1}']@(J[b_]-J[f'{n}_{j-1}'])
        for i,n in enumerate(FL):G[n]=G['spine']@eu((8*S_(2*w+i*2.1),0,11*li*S_(2*w+i*2.4)));X[n]=at(n)+[0,.07*S_(2*w+i*1.9)-.06+.10*(li-1)-.6*dr,0]
        return G,X
up=lambda **k:k;T_=(1,{})
def ha(u,a,b,n,k):return k*np.maximum(0,S_(tau*n*(u-a)/(b-a)))*bell(u,a,a+.05,b-.06,b)      # claps of laughter between a and b
if STAR==1:
    M=Mask(P,(),{});SL=['head','jaw','shard',*SH]
    def live(n=1,k=1.):
        def f(u,v):
            a=tau*u*n;v['hips']=v['hips']+np.array([.020*S_(a+1),.050*S_(a),.0])*k;v['turn']=v['turn']+np.array([2.*S_(a-.8),4.*S_(a*1+.5),2.5*S_(a+2)])*k;v['wave']=v['wave']+u*n;v['lag']=v['lag']+np.array([.02*S_(a),.025*S_(a-1.1),0])*k
        return f
    def rest(g=None,n=1):
        def f(u,v):
            v['wave']=v['wave']+u*n;e=1-bell(u,0,.12,.86,1);v['hips'][1]+=.03*S_(tau*u)*bell(u,0,.2,.8,1)
            if g:g(u,v)
        return f
    C['idle']=(3.6,[(0,{}),(.42,up(head=(0,-8,-5))),(.60,up(head=(-4,-6,-4))),(1,{})],lambda u,v:(live(1)(u,v),v.__setitem__('jaw',v['jaw']+ha(u,.52,.86,4,9)),v.__setitem__('apart',v['apart']+ha(u,.52,.86,4,.12))),True)
    def walk(u,v):
        a=tau*u;v['hips']=np.array([.03*S_(a),.05*S_(2*a),.05]);v['turn']=np.array([9+2*S_(2*a),5*S_(a),6*S_(a)]);v['wave']=np.array([2*u]);v['amp']=np.array([1.7]);v['lag']=np.array([-.02*S_(a),.03*S_(2*a-1.2),-.10]);v['jaw']=np.array([3+3*S_(2*a)])
    C['walk']=(.95,[(0,{})],walk,True)
    # it lunges, mouth open, and snaps
    C['attack']=(1.05,[(0,{}),(.27,up(hips=(0,.06,-.22),turn=(-16,0,0),jaw=(4,),lag=(0,-.05,.10))),(.42,up(hips=(0,-.04,.42),turn=(12,0,0),jaw=(17,),apart=(.25,),lag=(0,.05,-.14),amp=(2.2,))),(.50,up(hips=(0,-.05,.44),turn=(16,0,0),jaw=(0,),apart=(0,))),(.74,up(hips=(0,.03,.06),turn=(-3,0,0))),T_],rest(),False)
    # a whole turn like a thrown plate
    C['attack2']=(1.05,[(0,{}),(.25,up(hips=(-.14,.02,-.08),turn=(0,-38,10),lag=(.08,0,0))),(.43,up(hips=(.12,.0,.30),turn=(8,200,-12),jaw=(12,),lag=(-.10,.02,.02),roll=(8,))),(.62,up(hips=(.08,.0,.18),turn=(4,330,-6),jaw=(5,),roll=(5,))),(.84,up(turn=(0,360,0))),(1,up(turn=(0,360,0)))],rest(),False)
    # its broken piece flies off and claps back
    C['attack3']=(1.08,[(0,{}),(.28,up(hips=(0,.05,-.12),turn=(-8,14,6),apart=(.35,),jaw=(6,))),(.43,up(hips=(0,0,.24),turn=(6,-12,-6),apart=(1.7,),jaw=(15,),amp=(2.,))),(.56,up(hips=(0,0,.22),turn=(4,-10,-5),apart=(1.1,),jaw=(8,))),(.68,up(hips=(0,.02,.08),apart=(-.05,),jaw=(0,))),T_],rest(),False)
    # the sheet goes for them while it looks on
    C['attack4']=(1.18,[(0,{}),(.30,up(hips=(0,.16,-.12),turn=(-10,0,-8),lag=(0,-.10,-.30),cup=(.5,),roll=(-6,))),(.42,up(hips=(0,.24,-.06),turn=(12,0,6),lag=(0,.12,.55),cup=(-.45,),amp=(2.6,),roll=(6,),jaw=(12,))),(.58,up(hips=(0,.20,-.02),turn=(12,0,5),lag=(0,.06,.48),cup=(-.3,),amp=(2.2,),jaw=(5,))),(.82,up(lag=(0,.0,.05),hips=(0,.05,0))),T_],rest(n=2),False)
    # Last Laugh: it rises, holds its breath, and then it cannot stop
    C['cast']=(2.1,[(0,{}),(.20,up(hips=(0,-.12,-.05),turn=(18,0,0),lag=(0,-.06,0),cup=(-.2,))),(.42,up(hips=(0,.26,-.10),turn=(-24,0,0),apart=(.2,),lag=(0,.10,0),cup=(.35,))),(.48,up(hips=(0,.28,.06),turn=(4,0,0),jaw=(17,),apart=(1.0,),cup=(.6,),amp=(3.,))),(.78,up(hips=(0,.22,.06),turn=(-2,0,0),jaw=(13,),apart=(.7,),cup=(.5,),amp=(2.6,))),(.90,up(hips=(0,.05,0),jaw=(2,))),T_],lambda u,v:(rest(n=4)(u,v),v.__setitem__('turn',v['turn']+np.array([7,0,5])*S_(tau*u*9)*bell(u,.46,.50,.76,.86)),v.__setitem__('jaw',v['jaw']-6*np.maximum(0,S_(tau*u*9+1))*bell(u,.50,.54,.76,.84)),v.__setitem__('apart',v['apart']+.35*S_(tau*u*9)*bell(u,.50,.54,.76,.84))),False)
    C['hit']=(.46,[(0,{}),(.24,up(hips=(.05,.03,-.20),turn=(-18,-22,-10),apart=(.55,),jaw=(7,),lag=(0,-.04,-.04))),(.58,up(hips=(.02,0,-.06),turn=(-5,-7,-3),apart=(.1,))),T_],rest(),False)
    C['hit2']=(.50,[(0,{}),(.24,up(hips=(-.10,-.05,-.10),turn=(12,26,18),apart=(.7,),jaw=(9,),lag=(-.05,.03,-.03))),(.58,up(hips=(-.03,0,-.03),turn=(3,8,5),apart=(.12,))),T_],rest(),False)
    C['salute']=(2.1,[(0,{}),(.30,up(hips=(0,-.04,.10),turn=(38,0,0),lag=(0,.04,0),cup=(.35,))),(.52,up(hips=(0,-.04,.10),turn=(40,0,4),lag=(0,.04,0),cup=(.35,))),(.78,up(hips=(0,.03,0),turn=(-6,0,0),jaw=(8,))),T_],rest(n=2),False)
    C['display']=(2.8,[(0,{}),(.22,up(hips=(0,.10,0),turn=(-6,0,0),apart=(1.2,),jaw=(6,),cup=(.3,))),(.44,up(hips=(0,.14,.04),turn=(0,180,0),apart=(1.5,),jaw=(9,),roll=(9,),amp=(2.,))),(.68,up(hips=(0,.10,.04),turn=(0,360,0),apart=(1.1,),jaw=(6,),roll=(-6,))),(.80,up(turn=(0,360,0),apart=(-.04,),jaw=(0,))),(1,up(turn=(0,360,0)))],rest(n=3),False)
    C['taunt']=(2.0,[(0,{}),(.20,up(hips=(0,.0,.16),turn=(6,0,-16),jaw=(3,))),(.50,up(hips=(.03,.02,.18),turn=(4,0,18),jaw=(3,))),(.80,up(hips=(0,0,.12),turn=(6,0,-10))),T_],lambda u,v:(rest(n=2)(u,v),v.__setitem__('jaw',v['jaw']+ha(u,.12,.84,9,10)),v.__setitem__('hips',v['hips']+np.array([0,ha(u,.12,.84,9,.035),0])),v.__setitem__('apart',v['apart']+ha(u,.12,.84,9,.25))),False)
    C['watch']=(3.2,[(0,{}),(.20,up(turn=(3,-44,-10),hips=(-.05,.02,0))),(.44,up(turn=(4,-46,-14),hips=(-.05,.02,0))),(.58,up(turn=(2,40,10),hips=(.05,.02,0))),(.82,up(turn=(2,42,14),hips=(.05,.02,0))),T_],rest(n=1),False)
    C['death']=(2.0,[(0,{}),(.10,up(hips=(0,.08,-.10),turn=(-20,-8,-6),apart=(.5,),jaw=(10,))),(.26,up(hips=(0,.10,-.04),turn=(-10,6,4),apart=(.9,),jaw=(14,),flat=(0,),fall=(0,))),(.46,up(hips=(-.04,-.88,.06),turn=(-46,10,14),apart=(1.,),flat=(.55,),fall=(.9,),amp=(1.5,),jaw=(14,))),(.54,up(hips=(-.05,-.80,.06),turn=(-62,12,16),flat=(.8,),fall=(1,),amp=(1.,))),(.64,up(hips=(-.05,-.93,.06),turn=(-74,12,12),flat=(1,),amp=(.4,),fall=(1,),apart=(1.,))),(1,up(hips=(-.05,-.93,.06),turn=(-75,12,12),flat=(1,),amp=(0,),fall=(1,),apart=(1.,),jaw=(14,)))],lambda u,v:v.__setitem__('wave',np.array([1.5*u])),False)
elif STAR==2:
    ch=[dict(bones=[f'rag_{i}_0',f'rag_{i}_1'],tip=tip,k=[70,34],c=6,g=6,lim=[50,55]) for i,a,tip in json.load(open(f'{tag}-bones.json'))['hang']]
    for s in 'LR':ch+=[dict(bones=[f'sleeve_{s}_0',f'sleeve_{s}_1'],tip=J[f'sleeve_{s}_1']+[0,-.28,0],k=[34,20],c=5,g=9,lim=80),dict(bones=[f'wisp_{s}_0',f'wisp_{s}_1'],tip=J[f'wisp_{s}_1']+[0,.16,0],k=[90,60],c=8,g=-3,lim=26)]
    SL=['head','jaw']
    ST=up(hips=(0,.0,0),spine=(4,-4,2),head=(3,0,0),L=(.80,.20,.42),R=(.16,-.42,.70),La=(-.5,.5,.3),Ra=(-.5,.2,.5),Lp=(.6,-.7,-.4),Rp=(.95,.10,-.2),Lg=(.16,),Rg=(.30,));M=Ghost(P,ch,ST)
    def live(n=1,k=1.):
        def f(u,v):
            a=tau*u*n;v['hips']=v['hips']+np.array([.025*S_(a+1),.045*S_(a),0])*k;v['head']=v['head']+np.array([1.8*S_(a-.8),2.5*S_(a+.4),2*S_(a+2)])*k;v['L']=v['L']+np.array([.02*C_(a),.06*S_(a-.7),.03*S_(a)])*k;v['R']=v['R']+np.array([.03*S_(a),.05*S_(a-1.1),.02*C_(a)])*k;v['Lg']=v['Lg']+.10*S_(2*a)*k;v['Rg']=v['Rg']+.12*S_(2*a+1.4)*k
        return f
    def rest(g=None):
        def f(u,v):
            v['hips'][1]+=.03*S_(tau*u)*bell(u,0,.2,.8,1)
            if g:g(u,v)
        return f
    C['idle']=(4.0,[(0,{}),(.36,up(head=(2,-14,-9),spine=(4,-9,0),R=(.26,-.36,.70))),(.62,up(head=(-3,8,8),spine=(3,3,4),L=(.72,.28,.50))),(1,{})],lambda u,v:(live(1)(u,v),v.__setitem__('jaw',v['jaw']+ha(u,.50,.84,4,8)),v.__setitem__('spine',v['spine']+np.array([ha(u,.50,.84,4,3),0,0]))),True)
    def walk(u,v):
        a=tau*u;v['hips']=np.array([.035*S_(a),.045*S_(2*a),.05]);v['turn']=np.array([13,5*S_(a),0]);v['spine']=np.array([8,-8*S_(a),3*S_(a)]);v['head']=np.array([4,0,-5*S_(a)]);v['L']=np.array([.52,.02+.14*S_(a),.68+.16*C_(a)]);v['R']=np.array([.52,.02-.14*S_(a),.68-.16*C_(a)]);v['Rp']=np.array([.8,-.5,-.3]);v['Lp']=np.array([.8,-.5,-.3]);v['Lg']=v['Rg']=np.array([.28])
    C['walk']=(1.05,[(0,{})],walk,True);op=dict(Lg=(0.,),Rg=(0.,))
    C['attack']=(1.05,[(0,{}),(.27,up(hips=(0,.02,-.10),turn=(-4,24,0),spine=(-6,26,4),head=(0,-10,-6),L=(.62,.62,-.35),Lg=(.5,),R=(.30,-.30,.62))),(.43,up(hips=(0,-.04,.20),turn=(8,-18,0),spine=(14,-26,-3),head=(4,6,5),L=(-.05,-.04,.99),jaw=(9,),**op)),(.56,up(hips=(0,-.04,.18),turn=(8,-22,0),spine=(12,-30,-4),L=(-.30,-.30,.86),jaw=(4,),**op)),T_],rest(),False)
    C['attack2']=(1.05,[(0,{}),(.27,up(hips=(0,.0,-.08),turn=(0,-26,0),spine=(0,-28,-5),head=(0,14,6),R=(.80,.10,-.35),L=(.60,-.10,.60))),(.43,up(hips=(.04,.02,.18),turn=(4,22,0),spine=(6,26,5),head=(2,-6,-8),R=(.14,.30,.94),jaw=(9,),**op)),(.57,up(hips=(.04,.02,.16),turn=(2,30,0),spine=(4,34,5),R=(-.35,.62,.64),jaw=(4,),**op)),T_],rest(),False)
    C['attack3']=(1.08,[(0,{}),(.28,up(hips=(0,.10,-.12),turn=(-10,0,0),spine=(-16,0,0),head=(-12,0,0),L=(.72,.68,.10),R=(.72,.68,.10),Rg=(.4,),Lg=(.4,))),(.43,up(hips=(0,-.08,.22),turn=(12,0,0),spine=(24,0,0),head=(6,0,0),L=(.10,-.16,.96),R=(.10,-.16,.96),jaw=(12,),**op)),(.56,up(hips=(0,-.08,.20),turn=(12,0,0),spine=(24,0,0),L=(.06,-.40,.88),R=(.06,-.40,.88),jaw=(5,),**op)),T_],rest(),False)
    C['attack4']=(1.18,[(0,{}),(.32,up(hips=(0,-.02,-.12),turn=(-8,0,0),spine=(-14,0,0),head=(-24,0,0),jaw=(3,),L=(.80,-.25,-.10),R=(.80,-.25,-.10))),(.43,up(hips=(0,-.02,.34),turn=(16,0,0),spine=(16,0,0),head=(18,0,0),jaw=(15,),L=(.86,.10,-.40),R=(.86,.10,-.40),**op)),(.52,up(hips=(0,-.02,.36),turn=(16,0,0),spine=(16,0,0),head=(22,0,0),jaw=(0,),L=(.86,.16,-.42),R=(.86,.16,-.42),**op)),(.78,up(hips=(0,.02,.05))),T_],rest(),False)
    C['cast']=(2.1,[(0,{}),(.20,up(hips=(0,-.12,0),spine=(24,0,0),head=(22,0,0),L=(.20,.05,.60),R=(.20,.05,.60),Rg=(.5,),Lg=(.5,))),(.42,up(hips=(0,.12,-.08),turn=(-8,0,0),spine=(-20,0,0),head=(-26,0,0),L=(.60,.40,.20),R=(.60,.40,.20))),(.48,up(hips=(0,.16,.06),turn=(2,0,0),spine=(4,0,0),head=(2,0,0),jaw=(16,),L=(.92,.36,.10),R=(.92,.36,.10),**op)),(.78,up(hips=(0,.12,.05),spine=(-2,0,0),head=(-4,0,0),jaw=(12,),L=(.94,.26,.16),R=(.94,.26,.16),**op)),(.90,up(jaw=(2,))),T_],lambda u,v:(rest()(u,v),v.__setitem__('head',v['head']+np.array([6,0,4])*S_(tau*u*9)*bell(u,.46,.50,.76,.86)),v.__setitem__('spine',v['spine']+np.array([4,0,0])*S_(tau*u*9+.6)*bell(u,.46,.50,.76,.86)),v.__setitem__('jaw',v['jaw']-7*np.maximum(0,S_(tau*u*9+1))*bell(u,.50,.54,.76,.84))),False)
    C['hit']=(.46,[(0,{}),(.24,up(hips=(.03,-.02,-.14),spine=(-18,-16,-8),head=(-20,-16,-14),jaw=(6,),L=(.70,-.10,.10),R=(.55,-.30,.40))),(.58,up(hips=(0,0,-.05),spine=(-4,-5,-2),head=(-5,-5,-4))),T_],rest(),False)
    C['hit2']=(.50,[(0,{}),(.24,up(hips=(-.04,-.06,-.06),spine=(24,18,12),head=(20,20,18),jaw=(8,),L=(.50,-.20,.60),R=(.40,-.60,.40))),(.58,up(spine=(8,6,4),head=(7,6,6))),T_],rest(),False)
    C['salute']=(2.1,[(0,{}),(.24,up(L=(.86,.40,.10),R=(.86,.10,.10),spine=(-4,0,0),head=(-4,0,0),**op)),(.50,up(hips=(0,-.05,-.05),turn=(10,0,0),spine=(34,0,0),head=(40,0,8),L=(.90,.10,-.30),R=(-.20,-.20,.60),**op)),(.68,up(hips=(0,-.05,-.05),turn=(10,0,0),spine=(34,0,0),head=(40,0,8),L=(.90,.14,-.30),R=(-.20,-.20,.60),**op)),(.84,up(head=(-6,0,0),jaw=(7,))),T_],rest(),False)
    C['display']=(2.8,[(0,{}),(.22,up(hips=(0,.08,0),turn=(0,20,0),spine=(-6,10,6),head=(-4,-20,-12),L=(.55,.80,.15),R=(.90,-.10,.20),**op)),(.46,up(hips=(0,.10,.04),turn=(0,-20,0),spine=(-6,-10,-6),head=(-4,20,12),R=(.55,.80,.15),L=(.90,-.10,.20),jaw=(6,),**op)),(.72,up(hips=(0,.12,.06),spine=(-12,0,0),head=(-12,0,0),L=(.72,.68,.10),R=(.72,.68,.10),jaw=(12,),**op)),T_],lambda u,v:(rest()(u,v),v.__setitem__('jaw',v['jaw']-6*np.maximum(0,S_(tau*u*10))*bell(u,.62,.66,.80,.88))),False)
    # he hides behind his hands, and there he is again
    C['taunt']=(2.0,[(0,{}),(.20,up(hips=(0,0,.05),spine=(8,0,0),head=(10,0,0),L=(-.02,.34,.80),R=(-.02,.34,.80),La=(-.2,1,0),Ra=(-.2,1,0),**op)),(.38,up(hips=(0,-.03,.05),spine=(12,0,0),head=(14,0,0),L=(-.02,.34,.80),R=(-.02,.34,.80),La=(-.2,1,0),Ra=(-.2,1,0),**op)),(.48,up(hips=(0,.02,.14),spine=(6,0,0),head=(-2,0,-12),L=(.78,.46,.40),R=(.78,.46,.40),jaw=(11,),**op)),(.80,up(hips=(0,.02,.12),spine=(6,0,0),head=(-2,0,14),L=(.78,.40,.40),R=(.78,.40,.40),jaw=(9,),**op)),T_],lambda u,v:(rest()(u,v),v.__setitem__('jaw',v['jaw']-6*np.maximum(0,S_(tau*u*8))*bell(u,.50,.54,.80,.88))),False)
    C['watch']=(3.2,[(0,{}),(.20,up(head=(4,-46,-14),spine=(4,-16,0),L=(.50,-.10,.70),R=(.40,-.40,.60))),(.44,up(head=(5,-48,-18),spine=(4,-16,0),L=(.50,-.10,.70),R=(.40,-.40,.60))),(.58,up(head=(2,44,12),spine=(4,14,2))),(.82,up(head=(2,46,16),spine=(4,14,2))),T_],live(1,.8),False)
    # whoever was in the shroud leaves: it drops empty, and the mask falls on it and rocks
    C['death']=(2.0,[(0,{}),(.10,up(hips=(0,.05,-.08),spine=(-16,-6,-4),head=(-18,-8,-8),jaw=(12,),L=(.80,.50,.10),R=(.80,.40,.10))),(.24,up(hips=(0,.10,-.04),spine=(-10,4,4),head=(-24,6,6),jaw=(14,),L=(.60,.80,.10),R=(.60,.76,.10),sink=(0,),**op)),(.48,up(hips=(0,-.16,.02),spine=(10,0,4),head=(-40,6,10),jaw=(6,),L=(.90,.05,.30),R=(.90,.02,.34),sink=(.95,),**op)),(.58,up(hips=(0,-.20,.02),spine=(16,0,4),head=(-62,6,-8),jaw=(0,),L=(.92,-.06,.36),R=(.90,-.08,.40),sink=(1,),**op)),(.70,up(hips=(0,-.20,.02),spine=(16,0,4),head=(-54,6,7),sink=(1,),L=(.92,-.08,.36),R=(.90,-.10,.40),**op)),(1,up(hips=(0,-.20,.02),spine=(16,0,4),head=(-58,6,0),sink=(1,),L=(.92,-.08,.36),R=(.90,-.10,.40),jaw=(0,),**op))],None,False)
else:
    M=Crowd(P,(),{});SL=['head',*MK,*[f'{n}_0' for n in EN],*FL]
    def live(n=1,b=4,k=1.):
        def f(u,v):a=tau*u*n;v['wave']=v['wave']+u*n;v['beat']=v['beat']+u*b;v['up']=v['up']+.022*S_(a)*k;v['head']=v['head']+np.array([1.2*S_(a-.8),2.*S_(a+.4),1.4*S_(a+2)])*k;v['spine']=v['spine']+np.array([.8*S_(a),0,.8*S_(a+1)])*k
        return f
    def rest(g=None,n=1,b=4):
        def f(u,v):
            v['wave']=v['wave']+u*n;v['beat']=v['beat']+u*b;v['up']=v['up']+.02*S_(tau*u)*bell(u,0,.2,.8,1)
            if g:g(u,v)
        return f
    def roar(a,b,n,k):      # the great laugh: head, jaw and crown all shaking to one beat
        def g(u,v):e=bell(u,a,a+.05,b-.08,b);q=S_(tau*u*n);v['head']=v['head']+np.array([3.4,0,2.2])*q*e*k;v['jaw']=v['jaw']-8*k*np.maximum(0,S_(tau*u*n+1))*e;v['spine']=v['spine']+np.array([1.8,0,0])*S_(tau*u*n+.7)*e*k;v['up']=v['up']+.02*q*e*k
        return g
    C['idle']=(5.0,[(0,{}),(.34,up(head=(1,-7,-3),spine=(0,-3,-1),jaw=(-3,))),(.50,up(head=(-3,-5,-2),jaw=(3,),laugh=(1.2,))),(.78,up(head=(1,7,3),spine=(0,3,1),laugh=(1.,))),(1,{})],lambda u,v:(live(1,6)(u,v),roar(.44,.76,5,.7)(u,v)),True)
    def walk(u,v):      # the cloth carries it, one side and then the other
        a=tau*u;v['turn']=np.array([3,6*S_(a),-5*C_(a)]);v['hips']=np.array([.05*C_(a),.035*abs(S_(a)),.02]);v['spine']=np.array([4,-4*S_(a),3*C_(a)]);v['head']=np.array([2,-3*S_(a),3*C_(a)]);v['wave']=np.array([u]);v['beat']=np.array([3*u]);v['wild']=np.array([1.9]);v['jaw']=np.array([2*S_(2*a)])
    C['walk']=(1.25,[(0,{})],walk,True)
    C['attack']=(1.05,[(0,{}),(.27,up(hips=(0,.02,-.12),turn=(-7,0,0),spine=(-10,0,0),head=(-12,0,0),jaw=(-9,),curl=(.6,))),(.43,up(hips=(0,0,.16),turn=(5,0,0),spine=(13,0,0),head=(9,0,0),jaw=(12,),laugh=(1.6,),pop=(.5,),curl=(-.5,),lick=(1.8,))),(.58,up(hips=(0,0,.13),turn=(4,0,0),spine=(11,0,0),head=(7,0,0),jaw=(8,),laugh=(1.4,),pop=(.25,),lick=(1.6,))),T_],rest(),False)
    C['attack2']=(1.05,[(0,{}),(.27,up(turn=(0,-14,4),spine=(-3,-14,6),head=(-2,-16,10),jaw=(-8,),hips=(-.06,0,-.05))),(.43,up(turn=(3,14,-4),spine=(8,16,-6),head=(5,14,-12),jaw=(11,),hips=(.06,0,.12),laugh=(1.6,),pop=(.4,),wild=(2.4,))),(.57,up(turn=(2,18,-4),spine=(6,20,-6),head=(4,18,-12),jaw=(5,),hips=(.06,0,.10),laugh=(1.3,),wild=(2.,))),T_],rest(n=2),False)
    C['attack3']=(1.08,[(0,{}),(.29,up(hips=(0,-.04,-.04),head=(8,0,0),spine=(4,0,0),jaw=(-10,),pop=(-.25,),up=(-.06,))),(.43,up(hips=(0,.02,.05),head=(-5,0,0),jaw=(13,),pop=(1.7,),laugh=(2.2,),up=(.05,),lick=(1.8,))),(.60,up(head=(-3,0,0),jaw=(8,),pop=(1.1,),laugh=(1.8,))),(.80,up(pop=(0,),laugh=(1.,))),T_],rest(b=6),False)
    C['attack4']=(1.18,[(0,{}),(.32,up(hips=(0,.05,-.10),spine=(-12,0,0),head=(-10,0,0),up=(.10,),curl=(1.6,),wild=(.3,),jaw=(4,))),(.42,up(hips=(0,-.05,.14),spine=(10,0,0),head=(10,0,0),up=(-.06,),curl=(-1.1,),wild=(.4,),jaw=(-6,),pop=(.6,),laugh=(1.8,))),(.56,up(hips=(0,-.04,.12),spine=(8,0,0),head=(6,0,0),up=(-.03,),curl=(-.9,),jaw=(8,),laugh=(1.6,))),T_],rest(),False)
    C['cast']=(2.1,[(0,{}),(.20,up(hips=(0,-.04,0),spine=(8,0,0),head=(12,0,0),jaw=(-12,),up=(-.10,),laugh=(.1,),pop=(-.25,),curl=(.6,),lick=(.4,))),(.42,up(hips=(0,.02,-.12),spine=(-12,0,0),head=(-16,0,0),jaw=(-10,),up=(.08,),laugh=(.2,),pop=(-.2,),curl=(1.3,),lick=(.6,))),(.48,up(hips=(0,.02,.10),spine=(6,0,0),head=(0,0,0),jaw=(14,),up=(.10,),laugh=(2.6,),pop=(1.5,),curl=(-.7,),wild=(2.6,),lick=(2.2,))),(.78,up(hips=(0,.02,.08),spine=(2,0,0),head=(-4,0,0),jaw=(12,),up=(.07,),laugh=(2.2,),pop=(1.,),wild=(2.,),lick=(1.9,))),(.90,up(jaw=(0,),laugh=(1.,))),T_],rest(roar(.47,.86,9,1.2),n=3,b=9),False)
    C['hit']=(.46,[(0,{}),(.24,up(hips=(.02,0,-.08),spine=(-9,-7,-4),head=(-9,-9,-6),jaw=(5,),pop=(.6,),laugh=(1.4,))),(.58,up(spine=(-2,-2,-1),head=(-2,-3,-2),pop=(.1,))),T_],rest(b=2),False)
    C['hit2']=(.50,[(0,{}),(.24,up(hips=(-.03,-.02,-.05),spine=(9,9,7),head=(9,10,9),jaw=(-6,),pop=(.7,),laugh=(1.4,))),(.58,up(spine=(3,3,2),head=(3,3,3),pop=(.1,))),T_],rest(b=2),False)
    C['salute']=(2.2,[(0,{}),(.32,up(hips=(0,-.02,.06),spine=(14,0,0),head=(18,0,0),jaw=(-10,),curl=(.8,),laugh=(.2,))),(.54,up(hips=(0,-.02,.06),spine=(14,0,0),head=(18,0,3),jaw=(-10,),curl=(.9,),laugh=(.2,))),(.74,up(spine=(-5,0,0),head=(-8,0,0),jaw=(10,),laugh=(1.8,),pop=(.5,))),T_],rest(roar(.68,.92,8,.8)),False)
    C['display']=(3.0,[(0,{}),(.24,up(turn=(0,14,0),spine=(-4,10,4),head=(-5,14,8),jaw=(8,),pop=(1.2,),laugh=(1.6,),up=(.05,),lick=(1.6,))),(.52,up(turn=(0,-14,0),spine=(-4,-10,-4),head=(-5,-14,-8),jaw=(9,),pop=(1.5,),laugh=(1.8,),up=(.07,),lick=(1.8,),curl=(-.5,))),(.78,up(spine=(-6,0,0),head=(-8,0,0),jaw=(12,),pop=(.8,),laugh=(2.,),lick=(2.,))),T_],rest(roar(.56,.92,10,1.),n=2,b=9),False)
    C['taunt']=(2.1,[(0,{}),(.24,up(hips=(0,0,.08),spine=(8,0,-5),head=(4,0,-14),jaw=(-10,),laugh=(.2,))),(.44,up(hips=(0,0,.09),spine=(8,0,5),head=(4,0,14),jaw=(-8,),laugh=(.2,))),(.52,up(hips=(0,0,.10),spine=(4,0,0),head=(-4,0,6),jaw=(12,),laugh=(2.2,),pop=(.7,))),(.82,up(hips=(0,0,.08),spine=(4,0,0),head=(-3,0,-6),jaw=(9,),laugh=(2.,),pop=(.5,))),T_],rest(roar(.50,.90,8,1.),n=2,b=8),False)
    C['watch']=(3.4,[(0,{}),(.22,up(head=(3,-22,-5),spine=(1,-12,-2),turn=(0,-8,0),jaw=(-8,))),(.44,up(head=(4,-23,-8),spine=(1,-12,-2),turn=(0,-8,0),jaw=(-8,),laugh=(.2,))),(.60,up(head=(2,22,5),spine=(1,12,2),turn=(0,8,0),jaw=(-4,))),(.82,up(head=(2,23,8),spine=(1,12,2),turn=(0,8,0),jaw=(2,),laugh=(1.2,))),T_],live(1,4,.8),False)
    # the laugh goes out: the crown comes off in ones and twos, the fire dies, and the great face sits down in its cloth
    C['death']=(2.1,[(0,{}),(.12,up(spine=(-12,-4,-4),head=(-14,-5,-6),jaw=(14,),pop=(1.2,),laugh=(2.,),hips=(0,.02,-.06))),(.30,up(spine=(4,4,4),head=(4,5,6),jaw=(6,),pop=(1.6,),laugh=(1.,),drop=(.1,),up=(-.10,))),(.56,up(spine=(4,2,5),head=(-10,3,10),up=(-.62,),jaw=(-10,),pop=(.5,),laugh=(0,),drop=(.85,),wild=(.6,),curl=(-1.2,),lick=(-1,))),(.66,up(spine=(3,2,5),head=(-20,3,13),up=(-.58,),jaw=(-12,),pop=(0,),laugh=(0,),drop=(1,),wild=(.2,),curl=(-1.7,),lick=(-2,))),(1,up(spine=(3,2,5),head=(-18,3,12),up=(-.62,),jaw=(-12,),laugh=(0,),drop=(1,),wild=(0,),curl=(-1.8,),lick=(-2,)))],lambda u,v:(v.__setitem__('wave',np.array([u*1.2])),v.__setitem__('beat',np.array([u*5]))),False)
run(tag,M,C,sys.argv[2].split(',') if len(sys.argv)>2 else None,slide=SL,up=P.UP)
