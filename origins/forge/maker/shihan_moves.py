# How the Warrior of Shihan moves: python shihan_moves.py STAR [clip,clip]     (after shihan.py)
# He is stone: he holds still, moves all at once, and holds still again. The spear leaves his hand when he throws, and he draws it up out of the ground.
import sys,os,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from move import *
STAR=int(sys.argv[1]);tag=f's{STAR}';P=figure(tag);J=P.J;TAU=2*np.pi;sin,cos=np.sin,np.cos;sm=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));LEN={1:1.255,2:1.255,3:1.30}[STAR]
SIDE={1:('slab_a','slab_b'),2:(),3:('wing_R','wing_L')}[STAR]
class Stone(Mover):      # plant: his spear stands on the ground; free: it has left his hand and is at sp, pointing along sa
    BASE={**Mover.BASE,'plant':(1.,),'free':(0.,),'sp':(-.5,1.2,.3),'sa':(0,1,0),'sl':(0,0,0),'part':(0,),'hx':(0,0,0),'hr':(0,0,0),'hh':(0,0,0)}
    def solve(s,v):
        G,X=super().solve(v);J=s.J;h='arm_R_03';H=s.hand['R'];A=G[h];p=X[h]+A@(H['at']-J[h]);g=A@H['g'];w=float(v['plant'][0])
        if g[1]>.2:p=p-g*np.clip((p[1]-LEN*g[1])/g[1],-.5,.5)*w
        k=float(v['free'][0])
        if k>0:q=n_(v['sa']);f=n_(np.cross(q,[1,0,.01]));B=carry(H['g'],H['f'],q,f);p=p*(1-k)+v['sp']*k;A=between(A,B,k)
        G['staff']=A;X['staff']=p
        for m,b in zip((-1,1),SIDE):a=v['sl'];G[b]=eu((a[0],a[1]*m,a[2]*m+float(v['part'][0])*m));X[b]=J[b].copy()
        if STAR==2:G['hawk']=eu(v['hr']);X['hawk']=J['hawk']+v['hx'];G['hawk_head']=G['hawk']@eu(v['hh']);X['hawk_head']=X['hawk']+G['hawk']@(J['hawk_head']-J['hawk'])
        return G,X
LEGS=[(f'leg_{s}_01',f'leg_{s}_02',.110) for s in 'LR']+[(f'leg_{s}_02',f'leg_{s}_03',.080) for s in 'LR'];ch=[]
for i in range(8):a,b=J[f'kilt_{i}_1'],J[f'kilt_{i}_2'];an=i/8*TAU;ch.append(dict(bones=[f'kilt_{i}_1',f'kilt_{i}_2'],tip=b+(b-a),k=(190,110),c=13,g=5,r=.012,lim=(34,30),hit=LEGS)|{'with':('leg_L_01','leg_R_01',float(np.clip(.5+1.3*sin(an),0,1)),.90 if cos(an)>-.2 else .60)})
ch.append(dict(bones=['apron_1','apron_2'],tip=J['apron_2']+[0,-.34,.03],k=(150,90),c=11,g=6,r=.055,lim=(40,34),hit=LEGS))
wide={1:.13,2:.14,3:.16}[STAR]
S=dict(hips=(0,-.012,.0),turn=(0,-3,0),spine=(0,-2,0),head=(1,2,0),R=(.60,-.27,.44),Ra=(0,1,.0),Rp=(1,-.7,-.4),L=(.27,-.93,.08),La=(.1,-.1,1),Lp=(.8,-.1,-1),fL=(wide+.02,.03,0,12,0),fR=(wide+.02,-.01,0,18,0))
M=Stone(P,ch,S);X0=M.solve({k:np.array(b,float) for k,b in M.stand.items()})[1]['staff'];C={}
def still(k=1,n=1):
    def f(u,v):
        b=sin(TAU*u*n);v['hips'][1]+=.0025*b*k;v['spine'][0]-=.8*b*k;v['part']=v['part']+.7*(b+1)*k*(STAR==3)
        if STAR==2:q=u*n%1;v['hh']=v['hh']+[-4*sm(q,.55,.58)*(1-sm(q,.72,.75)),42*(sm(q,.10,.13)-sm(q,.34,.37))-55*(sm(q,.55,.58)-sm(q,.80,.83)),12*(sm(q,.20,.22)-sm(q,.34,.37))]
    return f
C['idle']=(5.6,[(0,{}),(.30,{}),(.34,dict(head=(2,-20,0),turn=(0,-5,0))),(.52,dict(head=(2,-20,0),turn=(0,-5,0))),(.56,dict(head=(1,14,0),turn=(0,0,0))),(.80,dict(head=(1,14,0),turn=(0,0,0))),(.86,{}),(1,{})],still(),True)
def step(t,st,duty,lift):
    if t<duty:k=t/duty;return st*(.5-k),0.,-13*max(0,1-k/.18)+28*max(0,(k-.62)/.38)**1.5
    k=(t-duty)/(1-duty);return st*(-.5+k*k*(3-2*k)),lift*sin(np.pi*k)**1.2,28*(1-k)**1.5-13*max(0,(k-.55)/.45)
def walk(u,v):
    c=cos(TAU*u);st={1:.46,2:.60,3:.54}[STAR]
    for q,ph in (('fL',0.),('fR',.5)):z,y,h=step((u+ph)%1,st,.62,.085);v[q]=np.array([wide-.015,z+.02,y,10,h])
    v['hips']=np.array([.020*cos(TAU*(u-.29)),-.032-.013*cos(2*TAU*(u-.02)),.02]);v['turn']=np.array([2,-6*c-2,-2.5*cos(TAU*(u-.29))]);v['spine']=np.array([3,8*c,1.5*cos(TAU*(u-.29))]);v['head']=np.array([2,0,0]);v['L']=np.array([.27,-.90,.10-.26*c]);v['La']=np.array([.1,-.2,1.])
    q=(u+.5)%1;pl=q<.62;v['R']=np.array([.60,-.27,.46+.16*c]);v['Ra']=np.array([0,1,.02+.22*c]);v['plant']=np.array([.55+.45*sm(-abs(q-.31),-.33,-.2)])
    j=np.exp(-((u%.5)/.06)**2)+np.exp(-((u%.5-.5)/.06)**2);v['sl']=np.array([-1.2*j,0,1.3*cos(TAU*(u-.29))*0+1.0*j]);v['part']=np.array([1.2*j*(STAR==3)])
    if STAR==2:h=(u*2)%1;v['hx']=np.array([0,.095*sin(np.pi*np.clip(h/.6,0,1)),.05*cos(TAU*h)]);v['hr']=np.array([10*sin(TAU*h),4*c,3*c]);v['hh']=np.array([-10*sin(TAU*h),0,0])
C['walk']=(1.10,[(0,{})],walk,True)
out=dict(fL=(wide+.03,.36,0,8,0),fR=(wide+.05,-.16,0,34,26));back=dict(fL=(wide+.02,.12,.04,10,0),fR=(wide+.04,-.10,0,30,3));aim=dict(plant=(0,))
bird=lambda a:dict(hr=(-14*a,0,0),hh=(-8*a,-14,0))
x0=X0;under=lambda y:tuple(x0+[0,y,0])
def throw(T,hard):      # drawn back over his shoulder, thrown, and then drawn up out of the ground beside him
    a,b=(.26,.40) if hard else (.24,.40);rel=b+.012;low=.03 if hard else 0
    K=[(0,{}),(a*.55,dict(hips=(0,-.02,-.04),turn=(0,-26,0),spine=(-2,-16,0),R=(.62,.12,.10),Ra=(.05,.5,.8),L=(.10,-.10,.86),La=(.3,.9,0),plant=(0,),head=(1,4,0),fL=(wide+.01,.16,.05,8,-8))),
      (a,dict(hips=(0,-.05-low,-.13),turn=(-3,-46,2),spine=(-9,-34,4),R=(.60,.30,-.40),Ra=(-.10,.14,1),Rp=(1,-.2,-.6),L=(.05,.06,.96),La=(.3,.9,0),Lg=(.3,),plant=(0,),head=(1,6,0),fL=(wide+.01,.30,.02,6,-10),fR=(wide+.06,-.16,0,40,6),free=(0,),**(bird(1) if STAR==2 else {}))),
      (a+.06,dict(R=(.60,.31,-.44),spine=(-10,-37,4),hips=(0,-.05-low,-.14))),
      (b,dict(hips=(.01,-.13-low,.18),turn=(7,16,-2),spine=(18,26,-3),R=(.10,.24,.93),Ra=(-.10,.02,1),Rp=(1,-.2,0),L=(.58,-.55,-.20),head=(2,0,0),free=(0,),sp=(-.12,1.52,1.0),sa=(0,.02,1),Rg=(1,),part=(9 if hard else 4,),**out)),
      (rel,dict(free=(1,),sp=(-.10,1.50,1.25),sa=(0,.0,1),Rg=(.2,))),(rel+.10,dict(sp=(-.02,1.02,4.6),sa=(0,-.20,1))),(rel+.115,dict(sp=(-.02,-3.,4.6),sa=(0,-.2,1))),(rel+.13,dict(sp=under(-3.2),sa=(0,1,0))),
      (b+.10,dict(hips=(.01,-.14-low,.18),turn=(9,24,-2),spine=(24,36,-3),R=(-.18,-.34,.80),Rg=(.3,),L=(.60,-.52,-.28),**out)),
      (.70,dict(hips=(-.02,-.13,.02),turn=(5,-6,2),spine=(14,-10,8),R=(.60,-.62,.30),Ra=(0,1,0),Rg=(.35,),L=(.30,-.86,.06),head=(8,-16,0),free=(1,),sp=under(-1.30),**back)),(.75,dict(R=(.60,-.62,.32),Rg=(1,),sp=under(-1.22))),
      (.93,dict(hips=(0,-.01,0),turn=(0,-3,0),spine=(-1,-2,0),R=(.60,-.24,.44),head=(1,2,0),free=(1,),sp=under(.03),sa=(0,1,0),part=(0,),plant=(1,))),(.97,dict(free=(1,),sp=under(0))),(1,dict(free=(0,),sp=under(0)))]
    return (T,K,None,False)
C['attack']=throw(1.45,False);C['cast']=throw(1.9,True)
C['attack2']=(1.05,[(0,{}),(.28,dict(hips=(-.01,-.05,-.11),turn=(0,-40,0),spine=(2,-24,0),R=(.52,-.28,-.26),Ra=(-.18,.16,1),L=(.02,-.22,.76),La=(-.1,.6,.8),Lg=(.4,),head=(2,4,0),fL=(wide,.20,.05,8,-10),plant=(0,))),(.34,dict(R=(.52,-.28,-.29))),
  (.44,dict(hips=(.02,-.14,.18),turn=(5,18,0),spine=(14,24,0),R=(.02,-.02,.97),Ra=(-.10,.10,1),L=(.52,-.60,-.22),head=(3,0,0),plant=(0,),part=(4,),**out)),(.56,dict(hips=(.02,-.14,.17),turn=(5,17,0),spine=(13,22,0),R=(.02,-.03,.94),Ra=(-.10,.09,1),plant=(0,),**out)),(.82,dict(plant=(.2,),**back)),(1,{})],None,False)
C['attack3']=(1.15,[(0,{}),(.30,dict(hips=(0,.012,-.03),turn=(-2,-8,0),spine=(-7,-6,0),R=(.52,.34,.42),Ra=(0,1,-.04),L=(.45,-.60,.30),head=(-4,0,0),plant=(0,),sl=(0,0,0))),(.38,dict(R=(.52,.38,.42),spine=(-8,-6,0))),(.45,dict(hips=(0,-.11,.04),turn=(3,2,0),spine=(12,3,0),R=(.52,-.38,.54),Ra=(0,1,.05),L=(.42,-.78,-.05),head=(8,0,0),plant=(1,),sl=(-3,0,2.),part=(6,),fL=(wide+.03,.10,0,12,0),fR=(wide+.05,-.04,0,20,0),**(dict(hx=(0,.09,0),hr=(-10,0,0)) if STAR==2 else {}))),(.52,dict(hx=(0,0,0),sl=(1.5,0,-1.))),(.62,dict(hips=(0,-.10,.04),spine=(11,3,0),R=(.52,-.37,.54),head=(6,0,0),plant=(1,),sl=(0,0,0))),(1,{})],None,False)
C['attack4']=(1.25,[(0,{}),(.31,dict(hips=(0,.0,-.07),turn=(-5,-14,0),spine=(-20,-8,0),head=(-7,0,0),R=(.20,.80,.02),Ra=(-.05,.40,-.9),Rp=(1,.2,-.2),L=(.12,.82,.30),La=(-.05,.40,-.9),Lp=(1,.2,-.2),fL=(wide,.20,.07,8,-10),plant=(0,))),(.37,dict(spine=(-22,-8,0))),
  (.46,dict(hips=(0,-.20,.17),turn=(12,8,0),spine=(38,8,0),head=(12,0,0),R=(.06,-.36,.88),Ra=(-.05,-.22,1),L=(-.02,-.14,.95),La=(-.05,-.22,1),plant=(0,),sl=(-2.5,0,1.5),part=(6,),**out)),(.52,dict(sl=(1.2,0,-.6))),(.62,dict(hips=(0,-.19,.16),turn=(12,8,0),spine=(35,8,0),head=(10,0,0),R=(.06,-.36,.85),Ra=(-.05,-.20,1),L=(-.02,-.14,.92),plant=(0,),sl=(0,0,0),**out)),(.84,dict(plant=(.1,),**back)),(1,{})],None,False)
C['hit']=(.47,[(0,{}),(.28,dict(hips=(0,-.03,-.05),turn=(-3,-14,-2),spine=(-9,-9,-4),head=(-6,-8,-4),L=(.44,-.66,.28),sl=(-2.5,0,1),part=(2,),**({'hx':(0,.05,-.02),'hr':(-12,0,0)} if STAR==2 else {}))),(.55,dict(hips=(0,-.025,-.03),spine=(-3,-5,-2))),(1,{})],None,False)
C['hit2']=(.53,[(0,{}),(.28,dict(hips=(.02,-.06,.03),turn=(5,8,4),spine=(14,8,5),head=(12,9,6),L=(.20,-.78,.34),sl=(2,0,-1),part=(2,),hh=(0,40,0))),(.55,dict(hips=(.01,-.035,.0),spine=(6,2,2),head=(5,5,2))),(1,{})],None,False)
C['salute']=(2.1,[(0,{}),(.22,dict(R=(.52,.02,.50),plant=(0,),L=(.27,-.93,.08))),(.40,dict(R=(.52,-.27,.50),plant=(1,),L=(-.28,-.38,.50),La=(.9,.3,.1),Lp=(1,-.3,-.2),sl=(-1.5,0,1))),(.50,dict(sl=(0,0,0),head=(22,0,0),spine=(6,0,0),L=(-.28,-.38,.50),La=(.9,.3,.1),Lp=(1,-.3,-.2),hh=(24,0,0),hr=(8,0,0))),(.72,dict(head=(22,0,0),spine=(6,0,0),L=(-.28,-.38,.50),La=(.9,.3,.1),Lp=(1,-.3,-.2),hh=(24,0,0),hr=(8,0,0))),(1,{})],None,False)
C['display']=(2.8,[(0,{}),(.18,dict(turn=(0,10,0),spine=(-6,8,0),head=(-4,-4,0),R=(.44,.62,.34),Ra=(.05,1,0),Rp=(1,-.3,-.2),L=(.50,-.62,.34),plant=(0,))),(.34,dict(R=(.40,.84,.22),Ra=(.05,1,0),spine=(-9,10,0),head=(-10,-4,0),plant=(0,),part=(8,),hh=(-24,0,0),hr=(-12,0,0))),(.62,dict(R=(.40,.84,.22),Ra=(.05,1,0),spine=(-9,6,0),head=(-10,4,0),L=(.50,-.62,.34),plant=(0,),part=(9,),hh=(-24,0,0),hr=(-12,0,0))),(.72,dict(R=(.60,-.30,.46),Ra=(0,1,0),plant=(1,),hips=(0,-.06,.02),spine=(6,0,0),head=(5,0,0),sl=(-3,0,2),part=(2,),L=(.36,-.84,.12))),(.78,dict(sl=(1,0,-1))),(.86,dict(sl=(0,0,0),hips=(0,-.02,0))),(1,{})],still(.5,2),False)
C['taunt']=(1.9,[(0,{}),(.20,dict(turn=(0,-16,0),spine=(3,-10,0),L=(.12,.02,.95),La=(.3,.9,0),Lg=(.9,),head=(3,12,0))),(.42,dict(turn=(0,-16,0),spine=(3,-10,0),L=(.12,.03,.96),La=(.3,.9,0),head=(3,12,0))),(.52,dict(L=(.12,-.22,.70),La=(.3,.9,0),spine=(6,-6,0),head=(8,10,0))),(.60,dict(L=(.12,.03,.95),La=(.3,.9,0),hh=(0,-35,0))),(.76,dict(turn=(0,-14,0),spine=(3,-9,0),L=(.12,.02,.93),La=(.3,.9,0),head=(3,12,0))),(1,{})],None,False)
C['watch']=(3.2,[(0,{}),(.14,dict(head=(1,-46,0),spine=(1,-9,0),turn=(0,-10,0))),(.44,dict(head=(1,-46,0),spine=(1,-9,0),turn=(0,-10,0))),(.52,dict(head=(1,44,0),spine=(1,9,0),turn=(0,3,0))),(.82,dict(head=(1,44,0),spine=(1,9,0),turn=(0,3,0))),(1,{})],still(.8,1),False)
# he goes down on one knee behind the spear, and then forward; what stood behind him comes apart
fall=dict(sl=(0,0,0),part=(0,))
if STAR==1:fall=[(.40,dict(sl=(0,0,1.5))),(.58,dict(sl=(-12,2,16),part=(0,))),(.72,dict(sl=(-60,6,34))),(.78,dict(sl=(-79,8,40))),(.82,dict(sl=(-76,8,39))),(1,dict(sl=(-80,8,41)))]
elif STAR==3:fall=[(.40,dict(sl=(0,0,1.5))),(.60,dict(sl=(-6,0,24))),(.74,dict(sl=(-16,0,70))),(.79,dict(sl=(-17,0,77))),(.83,dict(sl=(-16,0,74))),(1,dict(sl=(-17,0,78)))]
else:fall=[(.5,dict(hr=(0,0,0),hh=(0,-30,0),hx=(0,0,0))),(.72,dict(hr=(6,-24,0),hh=(26,-40,0),hx=(0,0,0))),(1,dict(hr=(8,-24,0),hh=(32,-40,0),hx=(0,0,0)))]
C['death']=(2.1,sorted([(0,{}),(.12,dict(hips=(0,-.03,-.05),turn=(-4,-10,-2),spine=(-11,-6,-4),head=(-10,-6,-4),L=(.48,-.40,.30))),(.32,dict(hips=(0,-.40,.05),turn=(6,-6,0),spine=(14,2,2),head=(20,0,4),R=(.42,.10,.60),Ra=(0,1,.05),plant=(1,),L=(.30,-.80,.30),fL=(wide+.03,.30,0,10,0),fR=(wide+.02,-.22,0,16,60),free=(0,))),(.46,dict(hips=(0,-.41,.06),turn=(8,-6,0),spine=(18,2,2),head=(24,0,5),R=(.42,.08,.62),plant=(1,),grip=(1,),fL=(wide+.03,.30,0,10,0),fR=(wide+.02,-.22,0,16,60),L=(.30,-.80,.30))),
  (.62,dict(hips=(.02,-.62,.24),turn=(52,-8,4),spine=(10,2,4),head=(56,10,6),R=(.52,.45,.40),Ra=(.3,.9,.4),L=(.50,.10,.70),plant=(.0,),Lg=(.2,),grip=(.35,),free=(0,),sp=(-.62,.35,.95),sa=(-.25,.15,1))),(.72,dict(hips=(.02,-.80,.32),turn=(86,-10,3),spine=(-2,2,4),head=(80,34,4),R=(.62,.72,.05),Ra=(.4,.9,.1),L=(.60,.66,.08),Lg=(.1,),Rg=(.5,),grip=(0,),free=(1,),sp=(-.66,.06,1.10),sa=(-.25,.01,1))),(.77,dict(hips=(.02,-.785,.32),turn=(84,-10,3))),(1,dict(hips=(.02,-.80,.32),turn=(87,-10,3),spine=(-2,2,4),head=(82,40,4),R=(.62,.72,.05),Ra=(.4,.9,.1),L=(.60,.66,.08),Lg=(.1,),Rg=(.4,),grip=(0,),free=(1,),plant=(0,),sp=(-.66,.045,1.10),sa=(-.25,.0,1)))]+fall,key=lambda k:k[0]),None,False)
if __name__=='__main__':run(tag,M,C,sys.argv[2].split(',') if len(sys.argv)>2 else None,slide=['staff']+['hawk']*(STAR==2))
