# How the Gallu move: python gallu_moves.py STAR [clip,clip]     (after gallu.py)
import sys,os,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from move import *
STAR=int(sys.argv[1]);tag=f'g{STAR}';I=json.load(open(tag+'.json'));Bn=json.load(open(tag+'-bones.json'));TAU=2*np.pi;sin,cos=np.sin,np.cos
class P_:pass
P=P_();P.B=Bn['order'];P.UP=Bn['up'];P.J={k:np.array(v) for k,v in I['joints'].items()};J=P.J;sm=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
LEGS=[(f'leg_{s}_01',f'leg_{s}_02',.115) for s in 'LR']+[(f'leg_{s}_02',f'leg_{s}_03',.085) for s in 'LR'];four=STAR==3;ch=[]
class Four(Mover):      # the first one's hips carry six more legs, each planted or stepping on its own, and three more heads
    BASE={**Mover.BASE,**{f'k{k}{S}':(0,0,0) for k in (2,3,4) for S in 'LR'},'h2':(0,0,0),'h3':(0,0,0),'h4':(0,0,0)}
    def solve(s,v):
        G,X=super().solve(v);J=s.J;g=float(v['grip'][0]);C=G['spine_03'];H=G['hips'];sh=np.array([0,0,.15])
        for k in (2,3,4):
            hd=C@part(C.T,.5)@eu(v[f'h{k}']);a,b=f'neck_{k}',f'head_{k}';X[a]=X['spine_03']+C@(J[a]-J['spine_03']);G[a]=between(C,hd,.5);X[b]=X[a]+G[a]@(J[b]-J[a]);G[b]=hd
            for S in 'LR':
                hp,kn,ak=[J[f'leg{k}_{S}_{i}'] for i in (1,2,3)];st=v[f'k{k}{S}'];A=X['hips']+H@(hp-J['hips']);T=(ak+sh+[st[0],st[2],st[1]])*g+(X['hips']+H@(ak-J['hips']))*(1-g);u0,f0=kn-hp,ak-kn;la,lb=np.linalg.norm(u0),np.linalg.norm(f0);r=T-A;d=np.clip(np.linalg.norm(r),.2,(la+lb)*.998);n=n_(r);W=n*d;out=n_((ak-J['hips'])*[1,0,1]);n0=n_(ak-hp);q0=n_(out-n0*(out@n0));qw=between(np.eye(3),H,1-g)@out;q=n_(qw-n*(qw@n));x=(d*d+la*la-lb*lb)/(2*d);y=np.sqrt(max(0,la*la-x*x));e=n*x+q*y;h0,h1=np.cross(q0,n0),np.cross(q,n)
                G[f'leg{k}_{S}_1']=carry(u0,h0,e,h1);G[f'leg{k}_{S}_2']=carry(f0,h0,W-e,h1);X[f'leg{k}_{S}_1']=A;X[f'leg{k}_{S}_2']=A+e;X[f'leg{k}_{S}_3']=A+W;G[f'leg{k}_{S}_3']=between(H,Rt.from_rotvec(np.cross([0,1,0],out)*min(.5,st[2]*4)).as_matrix(),g)
        return G,X
if not four:
    for i in range(10):
        a,b=J[f'kilt_{i}_1'],J[f'kilt_{i}_2'];an=i/10*TAU;ch.append({'with':('leg_L_01','leg_R_01',float(np.clip(.5+1.3*sin(an),0,1)),.92 if cos(an)>-.2 else .60)}|dict(bones=[f'kilt_{i}_1',f'kilt_{i}_2'],tip=b+(b-a)*1.0,k=(130,60),c=10,g=6,r=.012,lim=(38,40),hit=LEGS))
    ch.append(dict(bones=['knot_1','knot_2'],tip=J['knot_2']+[0,-.2,.03],k=(80,40),c=6,g=8,r=.03,lim=(40,40),hit=LEGS))
    if STAR==2:ch.append(dict(bones=['mace_1','mace_2'],tip=J['mace_2']+[.05,-.35,.04],k=(30,60),c=4,g=9,r=.10,lim=(50,20),hit=LEGS))
    Mv=Mover
else:
    for i in range(12):
        a,b=J[f'cloak_{i}_1'],J[f'cloak_{i}_2'];o=n_((b-a)*[1,0,1]);ch.append(dict(bones=[f'cloak_{i}_1',f'cloak_{i}_2'],tip=b+(b-a)*1.0+o*.05,k=(240,120),c=15,g=2.0,r=.05,lim=(13,16),hit=[('hips','spine_02',.22)]+([(f'arm_{q}_02',f'arm_{q}_03',.09) for q in 'LR'] if i in (1,2,10,11) else [])))
    Mv=Four
up=(0,1,.10)
if not four:S=dict(hips=(.0,-.030,0),turn=(0,-10,0),spine=(3,-4,0),head=(3,6,0),R=(.42,-.40,.42),Ra=(.06,1,.04),Rp=(1,-.5,-.6),L=(.30,-.86,.10),La=(0,-.2,1),Lp=(.7,-.2,-1),Lg=(.45,),fL=(.185,.13,0,14,0),fR=(.20,-.11,0,34,0))
else:S=dict(hips=(0,-.045,.15),turn=(0,0,0),spine=(2,0,0),head=(3,0,0),R=(.16,-.93,.02),L=(.16,-.93,.02),Rp=(.6,0,-1),Lp=(.6,0,-1),Ra=(0,-.3,1),La=(0,-.3,1),Rg=(.35,),Lg=(.35,),fL=(.15,.17,0,16,0),fR=(.15,.17,0,16,0))
M=Mv(P,ch,S);C={}
def breathe(k=1,n=1):
    def f(u,v):
        b=sin(TAU*u*n);v['hips'][1]+=.006*b*k;v['spine'][0]-=1.5*b*k
        if not four:v['R'][1]+=.010*b*k;v['L'][1]+=.018*sin(TAU*u*n-.5)*k
        else:
            for q,h in enumerate(('h2','h3','h4')):v[h]=v[h]+[2*sin(TAU*u*n+q*2),0,1.5*sin(TAU*u*n+q)]
    return f
def scan(u,v):      # each of the four looks its own way, and now and then all at the same thing
    breathe(1,2)(u,v);w=sm(u,.42,.50)*(1-sm(u,.70,.78));v['h2']=v['h2']+[0,(9*sin(TAU*u))*(1-w)-34*w,0];v['h3']=v['h3']+[0,(-9*sin(TAU*u+1))*(1-w)+34*w,0];v['h4']=v['h4']+[0,14*sin(TAU*u+2),0]
if four:C['idle']=(5.2,[(0,{}),(.25,dict(turn=(0,-3,0),head=(2,-12,1))),(.45,dict(turn=(0,0,0),head=(6,0,0))),(.72,dict(turn=(0,0,0),head=(6,0,0))),(.86,dict(turn=(0,3,0),head=(2,10,-1))),(1,{})],scan,True)
else:C['idle']=(5.2,[(0,{}),(.28,dict(head=(4,-16,3),hips=(-.016,-.034,-.006),turn=(0,-12,0))),(.46,dict(head=(4,-14,5),hips=(-.016,-.034,-.006),turn=(0,-12,0))),(.52,dict(head=(3,16,-7))),(.80,dict(head=(3,18,-8),turn=(0,-8,0),hips=(.014,-.03,.006))),(1,{})],breathe(1,2),True)      # the head turns at once, like a door
def step(t,st,duty,lift):
    if t<duty:k=t/duty;return st*(.5-k),0.,-14*max(0,1-k/.18)+30*max(0,(k-.62)/.38)**1.5
    k=(t-duty)/(1-duty);return st*(-.5+k*k*(3-2*k)),lift*sin(np.pi*k)**1.2,30*(1-k)**1.5-14*max(0,(k-.55)/.45)
def walk(u,v):
    c=cos(TAU*u)
    if four:      # many feet falling one after another, and the cloak hardly moves
        st,du=.40,.66
        for q,ph in (('fL',0.),('fR',.5)):z,y,h=step((u+ph)%1,st,du,.085);v[q]=np.array([.15,z+.17,y,16,h])
        for q,ph in (('k2L',.62),('k2R',.12),('k3L',.38),('k3R',.88),('k4L',.75),('k4R',.25)):z,y,h=step((u+ph)%1,st,du,.075);v[q]=np.array([0,z,y])
        v['hips']=np.array([.012*sin(TAU*u),-.05+.009*cos(2*TAU*u),.15]);v['turn']=np.array([2,3*c,1.5*sin(TAU*u)]);v['spine']=np.array([4,-3*c,-1.5*sin(TAU*u)]);v['head']=np.array([4,0,0]);v['h2']=v['h2']+[2*sin(2*TAU*u),-6,0];v['h3']=v['h3']+[2*sin(2*TAU*u+1),6,0];return
    st=.62
    for q,ph in (('fL',0.),('fR',.5)):z,y,h=step((u+ph)%1,st,.60,.10);v[q]=np.array([.12,z+.02,y,12,h])
    v['hips']=np.array([.022*cos(TAU*(u-.29)),-.040-.014*cos(2*TAU*(u-.02)),.02]);v['turn']=np.array([3,-8*c-3,-3*cos(TAU*(u-.29))]);v['spine']=np.array([5+1.5*sin(2*TAU*u),13*c,2*cos(TAU*(u-.29))]);v['head']=np.array([4,0,0]);v['L']=np.array([.24,-.84,.14-.32*c]);v['La']=np.array([.1,-.3,1.]);v['R']=np.array([.40,-.42+.02*sin(2*TAU*u),.36+.10*c]);v['Ra']=np.array([.06,1,.10+.08*c])
C['walk']=(1.15 if four else 1.05,[(0,{})],walk,True)
bk=dict(fL=(.15,.12,0,14,0),fR=(.17,-.10,0,34,0));out=dict(fL=(.19,.36,0,8,0),fR=(.21,-.15,0,36,26))
if not four:
    # a straight thrust, a low sweep, a hand that takes hold, and the staff brought down with both arms
    C['attack']=(1.05,[(0,{}),(.28,dict(hips=(-.01,-.05,-.09),turn=(0,-40,0),spine=(2,-22,0),R=(.50,-.30,-.22),Ra=(-.25,.10,1),L=(.0,-.25,.72),La=(-.2,.5,.8),head=(3,4,0),fL=(.15,.18,.05,8,-10))),(.34,dict(R=(.50,-.30,-.24))),
      (.44,dict(hips=(.02,-.13,.16),turn=(5,18,0),spine=(14,22,0),R=(.02,-.14,.96),Ra=(-.12,.26,1),L=(.50,-.60,-.20),head=(4,0,0),**out)),(.56,dict(hips=(.02,-.13,.15),turn=(5,17,0),spine=(13,20,0),R=(.02,-.15,.93),Ra=(-.12,.24,1),**out)),(.82,dict(fL=(.185,.22,.03,10,0),fR=(.20,-.115,0,34,3))),(1,{})],None,False)
    C['attack2']=(1.10,[(0,{}),(.30,dict(hips=(-.03,-.07,-.05),turn=(0,-50,0),spine=(6,-38,-4),R=(.82,-.16,-.22),Ra=(.85,.20,-.50),Rp=(.2,-.5,-1),L=(.05,-.25,.62),head=(2,-4,0))),(.45,dict(hips=(.02,-.13,.11),turn=(5,12,0),spine=(16,20,2),R=(.20,-.30,.88),Ra=(.12,.0,1),L=(.58,-.42,-.05),head=(4,0,0),**out)),
      (.54,dict(hips=(.04,-.13,.11),turn=(5,36,0),spine=(14,42,2),R=(-.58,-.26,.55),Ra=(-.97,.10,.05),L=(.62,-.5,-.2),head=(4,8,0))),(.68,dict(hips=(.04,-.12,.10),turn=(5,32,0),spine=(13,37,2),R=(-.56,-.30,.52),Ra=(-.93,.2,.1),head=(4,6,0),**out)),(.85,dict(R=(.0,-.38,.50),Ra=(-.35,.85,.30),fL=(.185,.22,.03,10,0),fR=(.20,-.115,0,34,3))),(1,{})],None,False)
    C['attack3']=(.95,[(0,{}),(.26,dict(hips=(-.01,-.05,-.07),turn=(0,8,0),spine=(2,30,0),L=(.44,-.20,-.32),La=(.2,.9,.2),Lg=(.1,),Lp=(.8,.2,-1),head=(2,-4,0),fL=(.15,.18,.05,8,-8))),(.42,dict(hips=(0,-.12,.18),turn=(6,-42,0),spine=(16,-32,0),L=(-.02,.0,.99),La=(.1,1,.1),Lg=(.05,),Lp=(1,-.3,0),R=(.55,-.36,.0),Ra=(.25,1,-.15),head=(4,2,0),**out)),(.48,dict(Lg=(1,))),
      (.60,dict(hips=(0,-.11,.08),turn=(3,-20,0),spine=(4,-6,0),L=(.05,-.28,.62),La=(.3,.9,.2),Lg=(1,),**out)),(.80,dict(fL=(.185,.22,.03,10,0),fR=(.20,-.115,0,34,3))),(1,{})],None,False)
    C['attack4']=(1.15,[(0,{}),(.30,dict(hips=(0,.0,-.06),turn=(-5,-10,0),spine=(-20,-4,0),head=(-8,0,0),R=(.18,.82,.10),Ra=(-.05,.45,-.9),Rp=(1,.2,-.2),L=(.18,.84,.18),La=(-.05,.45,-.9),Lg=(1,),Lp=(1,.2,-.2),fL=(.15,.20,.07,8,-10))),(.36,dict(spine=(-22,-4,0))),
      (.45,dict(hips=(0,-.19,.16),turn=(12,6,0),spine=(38,6,0),head=(14,0,0),R=(.04,-.42,.86),Ra=(-.05,-.35,1),L=(.02,-.20,.92),La=(-.05,-.35,1),Lg=(1,),**out)),(.62,dict(hips=(0,-.18,.15),turn=(12,6,0),spine=(35,6,0),head=(12,0,0),R=(.04,-.42,.83),Ra=(-.05,-.32,1),L=(.02,-.20,.90),Lg=(1,),**out)),(.84,dict(fL=(.185,.22,.03,10,0),fR=(.20,-.115,0,34,3))),(1,{})],None,False)
    # Take Her Away: both arms open wide, close on whoever is there, and drag them in
    C['cast']=(1.7,[(0,{}),(.18,dict(hips=(0,.0,-.07),turn=(-3,0,0),spine=(-14,0,0),head=(-10,0,0),R=(.74,.30,.10),Ra=(.35,1,-.1),L=(.76,.34,.10),La=(.3,1,0),Lg=(.05,),Lp=(.3,-.8,-.6))),(.30,dict(hips=(0,.01,-.09),spine=(-18,0,0),head=(-13,0,0),R=(.80,.36,-.05),L=(.82,.40,-.04),Lg=(.0,))),(.44,dict(hips=(0,-.16,.24),turn=(8,0,0),spine=(24,0,0),head=(6,0,0),R=(.18,-.10,.95),Ra=(.5,.85,.3),L=(.10,-.06,.97),La=(.4,1,.1),Lg=(.1,),Lp=(1,0,-.2),fL=(.17,.42,0,8,0),fR=(.19,-.14,0,36,34))),(.49,dict(Lg=(1,))),
      (.62,dict(hips=(0,-.12,-.02),turn=(-2,-14,0),spine=(4,-14,0),head=(8,10,0),R=(.16,-.42,.50),Ra=(.15,1,.1),L=(-.10,-.34,.52),La=(.5,.8,0),Lg=(1,),fL=(.17,.42,0,8,0),fR=(.19,-.14,0,36,10))),(.76,dict(hips=(0,-.11,-.03),turn=(-2,-16,0),spine=(3,-16,0),L=(-.10,-.36,.50),Lg=(1,),fL=(.17,.42,0,8,0),fR=(.19,-.14,0,36,6))),(.90,dict(fL=(.155,.24,.04,10,0),fR=(.175,-.11,0,34,2))),(1,{})],None,False)
    C['hit']=(.47,[(0,{}),(.28,dict(hips=(0,-.06,-.09),turn=(-5,-22,-4),spine=(-15,-16,-8),head=(-10,-12,-8),L=(.46,-.55,.28))),(.55,dict(hips=(0,-.05,-.05),spine=(-6,-10,-4),head=(-2,-4,-2))),(1,{})],None,False)
    C['hit2']=(.53,[(0,{}),(.28,dict(hips=(.02,-.10,-.05),turn=(7,0,6),spine=(22,12,9),head=(18,14,10),L=(.12,-.62,.34))),(.55,dict(hips=(.01,-.06,-.03),spine=(11,3,4),head=(8,8,3))),(1,{})],None,False)
    C['salute']=(2.0,[(0,{}),(.25,dict(hips=(0,-.01,0),turn=(0,0,0),spine=(0,0,0),head=(0,0,0),L=(.14,-.95,.02),fL=(.12,.0,0,12,0),fR=(.12,-.0,0,12,0))),(.45,dict(spine=(22,0,0),head=(34,0,0),hips=(0,-.015,-.05),L=(.10,-.92,.22))),(.64,dict(spine=(22,0,0),head=(34,0,0),hips=(0,-.015,-.05),L=(.10,-.92,.22))),(.82,dict(spine=(0,0,0),head=(0,0,0),turn=(0,0,0),hips=(0,-.012,0),fL=(.12,.0,0,12,0),fR=(.12,-.0,0,12,0),L=(.16,-.93,.04))),(1,{})],None,False)
    C['display']=(2.7,[(0,{}),(.20,dict(hips=(0,.0,.0),turn=(-2,6,0),spine=(-12,6,0),head=(-12,0,0),R=(.40,.62,.30),Ra=(.10,1,.0),Rp=(1,-.3,-.2),L=(.72,.10,.24),La=(.4,1,0),Lg=(.1,),Lp=(.6,-1,-.3))),(.42,dict(R=(.40,.70,.26),spine=(-14,10,0),head=(-14,20,8),L=(.76,.16,.20),Lg=(.0,))),(.58,dict(R=(.40,.70,.26),spine=(-14,-4,0),head=(-14,-20,-8),L=(.76,.16,.20))),(.68,dict(R=(.40,-.30,.44),spine=(6,0,0),hips=(0,-.06,.0),head=(4,0,0),L=(.40,-.70,.20))),(.80,dict(R=(.42,-.38,.42),spine=(2,-2,0))),(1,{})],breathe(.5,2),False)
    C['taunt']=(1.9,[(0,{}),(.18,dict(turn=(0,-24,0),spine=(4,-14,0),head=(4,20,10),L=(.10,-.05,.92),La=(.1,.9,.1),Lg=(.05,))),(.30,dict(L=(.10,-.02,.94),head=(4,22,16),Lg=(.0,))),(.38,dict(L=(.10,-.10,.70),Lg=(.85,))),(.46,dict(L=(.10,-.02,.92),Lg=(.05,))),(.54,dict(L=(.10,-.12,.66),Lg=(.9,))),(.66,dict(L=(.12,-.10,.70),Lg=(.9,),head=(4,20,-14),turn=(0,-20,0),spine=(4,-12,0))),(1,{})],None,False)
    C['watch']=(3.1,[(0,{}),(.16,dict(head=(2,-52,4),spine=(2,-12,0),turn=(0,-16,0))),(.42,dict(head=(2,-54,6),spine=(2,-12,0),turn=(0,-16,0))),(.50,dict(head=(2,50,-4),spine=(2,12,0),turn=(0,-4,0))),(.78,dict(head=(2,52,-6),spine=(2,12,0),turn=(0,-4,0))),(1,{})],breathe(.8,1),False)
    # he folds at the knees like wet clay, and goes down on his back
    C['death']=(1.9,[(0,{}),(.10,dict(hips=(0,-.05,-.09),turn=(-5,-14,-3),spine=(-16,-8,-6),head=(-16,-8,-8),L=(.50,-.30,.30))),(.30,dict(hips=(0,-.36,-.02),turn=(6,-8,0),spine=(24,4,4),head=(28,0,6),R=(.36,-.24,.52),Ra=(.05,1,.15),L=(.20,-.75,.36),fL=(.15,.22,0,10,0),fR=(.17,-.26,0,20,55))),(.42,dict(hips=(0,-.36,-.03),turn=(4,-8,0),spine=(18,2,2),head=(20,-6,-8),R=(.36,-.22,.52),fL=(.15,.22,0,10,0),fR=(.17,-.26,0,20,55),grip=(1,))),(.54,dict(hips=(.02,-.52,-.12),turn=(-24,-4,4),spine=(2,0,4),head=(10,-4,-6),R=(.62,.0,.40),Ra=(.6,.8,.3),L=(.60,-.10,.42),Lg=(.2,),grip=(.8,))),
      (.68,dict(hips=(.02,-.80,-.30),turn=(-84,-4,4),spine=(-3,0,2),head=(-80,6,-6),R=(.80,.35,-.02),Ra=(.75,.62,.12),L=(.80,.10,-.02),Lg=(.1,),grip=(0,))),(.74,dict(hips=(.02,-.785,-.30),turn=(-82,-4,4),head=(-74,10,-8),grip=(0,))),(1,dict(hips=(.02,-.80,-.30),turn=(-86,-4,4),spine=(-2,0,2),head=(-86,22,-6),R=(.80,.35,-.03),Ra=(.75,.62,.10),L=(.80,.08,-.03),Lg=(.1,),grip=(0,)))],None,False)
else:
    # hands come out of the cloak, and go back into it
    F0=dict(fL=(.15,.17,0,16,0),fR=(.15,.17,0,16,0));lunge=dict(fL=(.16,.40,0,10,0),fR=(.15,.17,0,16,14),k4L=(0,.06,0),k4R=(0,.06,0))
    def alert(u,v):v['h2']=v['h2']+[4,-40*sm(u,.05,.3)*(1-sm(u,.75,1)),0];v['h3']=v['h3']+[4,40*sm(u,.05,.3)*(1-sm(u,.75,1)),0]
    def claw(m):      # one arm swung down across
        a,b=('R','L') if m<0 else ('L','R');s=-m
        return (1.10,[(0,{}),(.28,{'hips':(-m*.01,-.03,.08),'turn':(-3,m*16,0),'spine':(-6,m*24,0),'head':(0,-m*10,0),a:(.62,.46,.28),a+'a':(.3,1,-.2),a+'g':(.15,),a+'p':(1,-.2,-.3),'fL' if m>0 else 'fR':(.15,.26,.06,12,-8)}),(.36,{a:(.60,.54,.24),a+'g':(.1,)}),(.47,{'hips':(m*.01,-.13,.30),'turn':(8,-m*10,0),'spine':(26,-m*20,0),'head':(4,0,0),a:(-.10,-.36,.95),a+'a':(-.6,.3,.7),a+'g':(.30,),a+'p':(1,.2,0),**lunge}),(.60,{'hips':(m*.01,-.12,.28),'turn':(8,-m*12,0),'spine':(24,-m*24,0),a:(-.34,-.58,.72),a+'a':(-.8,.1,.6),a+'g':(.6,),**lunge}),(.84,{a:(.10,-.85,.26),'fL':(.155,.24,.03,14,0),'fR':(.15,.17,0,16,2)}),(1,{})],alert,False)
    C['attack']=claw(-1);C['attack2']=claw(1)
    C['attack3']=(1.0,[(0,{}),(.26,dict(hips=(0,-.09,.05),turn=(3,0,0),spine=(12,0,0),head=(-4,0,0),R=(.30,-.50,.10),L=(.30,-.50,.10),Rg=(.1,),Lg=(.1,))),(.42,dict(hips=(0,-.13,.36),turn=(10,0,0),spine=(18,0,0),head=(-2,0,0),R=(.10,-.10,.98),L=(.10,-.10,.98),Ra=(.6,.8,.2),La=(.6,.8,.2),Rg=(.05,),Lg=(.05,),Rp=(1,-.3,0),Lp=(1,-.3,0),**lunge)),(.48,dict(Rg=(.9,),Lg=(.9,))),(.62,dict(hips=(0,-.09,.14),turn=(2,0,0),spine=(6,0,0),R=(.05,-.40,.55),L=(.05,-.40,.55),Rg=(.9,),Lg=(.9,),**lunge)),(.84,dict(fL=(.155,.24,.03,14,0))),(1,{})],alert,False)
    C['attack4']=(1.2,[(0,{}),(.30,dict(hips=(0,.01,.09),turn=(-6,0,0),spine=(-16,0,0),head=(-10,0,0),R=(.34,.90,.20),L=(.34,.90,.20),Ra=(.1,1,-.3),La=(.1,1,-.3),Rg=(1,),Lg=(1,),Rp=(1,0,-.2),Lp=(1,0,-.2),fL=(.15,.24,.07,14,-8))),(.37,dict(spine=(-19,0,0))),(.47,dict(hips=(0,-.19,.32),turn=(14,0,0),spine=(38,0,0),head=(12,0,0),R=(.02,-.48,.84),L=(.02,-.48,.84),Ra=(-.3,.6,.7),La=(-.3,.6,.7),Rg=(1,),Lg=(1,),**lunge)),(.62,dict(hips=(0,-.18,.31),turn=(14,0,0),spine=(35,0,0),R=(.02,-.50,.82),L=(.02,-.50,.82),Rg=(1,),Lg=(1,),**lunge)),(.86,dict(fL=(.155,.24,.03,14,0))),(1,{})],alert,False)
    def gate(u,v):alert(u,v);w=sm(u,.05,.25)*(1-sm(u,.38,.46));v['h4']=v['h4']+[-10*w,0,0]
    C['cast']=(1.8,[(0,{}),(.18,dict(hips=(0,.0,.09),turn=(-4,0,0),spine=(-14,0,0),head=(-12,0,0),R=(.80,.40,.12),L=(.80,.40,.12),Ra=(.3,1,0),La=(.3,1,0),Rg=(.1,),Lg=(.1,),Rp=(.3,-1,-.4),Lp=(.3,-1,-.4))),(.30,dict(hips=(0,.02,.06),turn=(-6,0,0),spine=(-19,0,0),head=(-16,0,0),R=(.86,.48,-.02),L=(.86,.48,-.02),Rg=(.0,),Lg=(.0,))),(.44,dict(hips=(0,-.17,.42),turn=(12,0,0),spine=(26,0,0),head=(2,0,0),R=(.24,-.10,.95),L=(.24,-.10,.95),Ra=(.5,.9,.1),La=(.5,.9,.1),Rg=(.05,),Lg=(.05,),Rp=(1,0,0),Lp=(1,0,0),fL=(.17,.46,0,10,0),fR=(.15,.17,0,16,24),k2L=(0,.08,0),k3R=(0,.08,0),k4L=(0,.10,0),k4R=(0,.10,0))),(.50,dict(Rg=(1,),Lg=(1,))),
      (.62,dict(hips=(0,-.10,.10),turn=(0,0,0),spine=(8,0,0),head=(12,0,0),R=(-.08,-.42,.50),L=(-.08,-.42,.50),Rg=(1,),Lg=(1,),fL=(.17,.46,0,10,0),fR=(.15,.17,0,16,0),k2L=(0,.08,0),k3R=(0,.08,0),k4L=(0,.10,0),k4R=(0,.10,0))),(.78,dict(hips=(0,-.09,.10),spine=(7,0,0),R=(-.02,-.60,.36),L=(-.02,-.60,.36),Rg=(1,),Lg=(1,),fL=(.17,.42,0,10,0))),(.90,dict(fL=(.155,.28,.04,14,0),k2L=(0,.03,.02),k3R=(0,.03,.02))),(1,{})],gate,False)
    C['hit']=(.47,[(0,{}),(.28,dict(hips=(0,-.08,.05),turn=(-4,-8,-4),spine=(-12,-8,-6),head=(-10,-12,-8),h2=(-8,10,6),h3=(-8,-10,-6))),(.55,dict(hips=(0,-.06,.10),spine=(-4,-3,-2),head=(-2,-4,-2))),(1,{})],None,False)
    C['hit2']=(.53,[(0,{}),(.28,dict(hips=(.02,-.11,.10),turn=(7,6,5),spine=(16,8,7),head=(16,12,8),h2=(10,-8,6),h3=(10,8,6),h4=(-8,0,4))),(.55,dict(hips=(.01,-.07,.13),spine=(7,2,2),head=(7,4,3))),(1,{})],None,False)
    C['salute']=(2.2,[(0,{}),(.30,dict(spine=(16,0,0),head=(34,0,0),h2=(26,-20,0),h3=(26,20,0),h4=(20,0,0),hips=(0,-.07,.11))),(.62,dict(spine=(16,0,0),head=(35,0,0),h2=(27,-20,0),h3=(27,20,0),h4=(20,0,0),hips=(0,-.07,.11))),(.84,dict(spine=(-1,0,0),head=(0,0,0))),(1,{})],None,False)
    C['display']=(2.8,[(0,{}),(.14,dict(hips=(0,-.11,.12),spine=(12,0,0),head=(14,0,0),h2=(14,-20,0),h3=(14,20,0))),(.32,dict(hips=(0,.005,.13),turn=(-4,0,0),spine=(-14,0,0),head=(-12,0,0),R=(.88,.30,.16),L=(.88,.30,.16),Ra=(.3,1,0),La=(.3,1,0),Rg=(.05,),Lg=(.05,),Rp=(.2,-1,-.3),Lp=(.2,-1,-.3),h2=(-10,-26,0),h3=(-10,26,0),h4=(8,0,0))),(.48,dict(R=(.90,.40,.10),L=(.90,.40,.10),head=(-14,10,0),spine=(-15,3,0))),(.64,dict(hips=(0,.005,.13),turn=(-4,0,0),R=(.88,.36,.12),L=(.88,.36,.12),Rg=(.1,),Lg=(.1,),head=(-13,-10,0),spine=(-14,-3,0),h2=(-10,-26,0),h3=(-10,26,0))),(.80,dict(hips=(0,-.07,.15),spine=(6,0,0),head=(5,0,0),R=(.20,-.86,.16),L=(.20,-.86,.16))),(1,{})],breathe(.5,2),False)
    C['taunt']=(1.9,[(0,{}),(.20,dict(R=(.14,-.06,.94),Ra=(.1,.9,.1),Rg=(.05,),Rp=(1,-.3,0),spine=(8,8,0),head=(4,-4,12),h2=(4,-46,-10),h3=(4,46,10))),(.32,dict(Rg=(.0,),R=(.14,-.03,.95))),(.40,dict(R=(.14,-.12,.68),Rg=(.85,))),(.48,dict(R=(.14,-.03,.94),Rg=(.05,))),(.56,dict(R=(.14,-.14,.64),Rg=(.9,))),(.70,dict(R=(.14,-.20,.56),Rg=(.9,),spine=(7,6,0),head=(4,-4,-12),h2=(4,-46,10),h3=(4,46,-10))),(1,{})],None,False)
    C['watch']=(3.3,[(0,{}),(.18,dict(turn=(0,-14,0),spine=(2,-10,0),head=(2,-34,0),h2=(2,-24,0),h3=(2,-24,0),h4=(2,-24,0))),(.42,dict(turn=(0,-14,0),spine=(2,-10,0),head=(2,-36,0),h2=(2,-26,0),h3=(2,-26,0),h4=(2,-26,0))),(.52,dict(turn=(0,14,0),spine=(2,10,0),head=(2,34,0),h2=(2,24,0),h3=(2,24,0),h4=(2,24,0))),(.80,dict(turn=(0,14,0),spine=(2,10,0),head=(2,36,0),h2=(2,26,0),h3=(2,26,0),h4=(2,26,0))),(1,{})],breathe(.8,1),False)
    # the four go down together, knees first, the posts leaning, and the cloak settles over them
    low=dict(k2L=(.10,.04,0),k2R=(.10,-.04,0),k3L=(-.10,-.04,0),k3R=(-.10,.04,0),k4L=(0,-.10,0),k4R=(0,-.10,0))
    C['death']=(2.0,[(0,{}),(.12,dict(hips=(0,-.03,.06),turn=(-6,-5,-4),spine=(-14,-6,-6),head=(-24,-10,-6),R=(.55,.10,.40),L=(.55,.10,.40),h2=(-18,0,8),h3=(-18,0,-8),h4=(14,0,0))),(.30,dict(hips=(0,-.36,.14),turn=(8,2,2),spine=(12,2,2),head=(26,6,4),R=(.40,-.55,.52),L=(.40,-.55,.52),h2=(20,-10,-6),h3=(20,10,6),h4=(-6,0,0),fL=(.18,.24,0,20,0),fR=(.18,.24,0,20,0),**low)),(.42,dict(hips=(0,-.30,.13),turn=(4,2,3),spine=(2,2,3),head=(-6,10,8),h2=(-8,0,4),h3=(-4,0,-4))),(.60,dict(hips=(-.03,-.66,.12),turn=(14,4,8),spine=(16,4,6),head=(36,10,10),R=(.60,-.45,.45),L=(.60,-.45,.45),h2=(34,-10,-8),h3=(32,10,10),h4=(20,0,8),fL=(.26,.34,0,34,0),fR=(.26,.30,0,34,0),**low)),(.68,dict(hips=(-.04,-.70,.12),turn=(18,4,10),spine=(20,4,8),head=(44,10,10))),(.74,dict(hips=(-.04,-.685,.12))),(1,dict(hips=(-.05,-.71,.12),turn=(20,5,13),spine=(24,5,9),head=(58,12,12),R=(.62,-.42,.40),L=(.62,-.42,.40),h2=(46,-10,-10),h3=(44,10,12),h4=(30,0,12),fL=(.26,.34,0,34,0),fR=(.26,.30,0,34,0),**low))],None,False)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    def one(n):T,k,e,l=C[n];return n,M.clip(T,k,e,l)
    with ProcessPoolExecutor(4,mp_context=mp.get_context('fork')) as ex:write(tag,C,dict(ex.map(one,sys.argv[2].split(',') if len(sys.argv)>2 else list(C))),J)
