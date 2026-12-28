# How the Baaras Root moves: python baaras_moves.py STAR [clip,clip]. One and two stars tear their feet out of the ground at every step.
# Three stars cannot walk: it plants its root hands and drags the whole tree after them.
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from move import *
STAR=int(sys.argv[1]);tag=f'b{STAR}';P=figure(tag);J=P.J;tau=2*np.pi;S_=np.sin;ss=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));C={}
if STAR<3:
    z=.50 if STAR==1 else 1.;ch=[]
    if STAR==1:
        for S in 'LR':ch.append(dict(bones=[f'horn_{S}_{i}' for i in (1,2,3)],tip=J[f'leaf_{S}_1'],k=[420,260,170],c=9,g=0,lim=[14,20,26]))
        for b in P.B:
            if b.startswith('leaf') and b.endswith('b'):a=b[:-1];ch.append(dict(bones=[a,b],tip=J[b]+[0,-.15,0],k=[260,130],c=6,g=3,lim=[20,38]))
    else:
        BK=[('spine_02','neck_01',.17)]
        for i in range(3):ch.append(dict(bones=[f'mane_{i}_{k}' for k in (1,2,3)],tip=J[f'mane_{i}_3']+[0,-.16,-.05],k=[190,130,90],c=7,g=2,lim=[18,24,30],hit=BK,r=.02))
        ch.append(dict(bones=['rope_1','rope_2','rope_3'],tip=J['rope_3']+[0,-.16,0],k=0,c=2.6,g=9.8,lim=[60,60,60],hit=[(f'leg_{S}_01',f'leg_{S}_02',.15) for S in 'LR'],r=.02));ch.append(dict(bones=['beard_1','beard_2'],tip=J['beard_2']+[0,-.13,.0],k=[120,70],c=6,g=5,lim=[30,40],hit=[('spine_02','spine_03',.16)],r=.03))
    st=dict(hips=(0,-.030*z,0),turn=(3,-10,0),spine=(15,-4,0),head=(8,4,0),R=(.40,-.78,.20),L=(.36,-.80,.32),Rp=(1,-.2,-.6),Lp=(1,-.2,-.5),Ra=(.1,.2,1),La=(.1,.2,1),Rg=(.16,),Lg=(.16,),fL=(.235*z,.09*z,0,10,0),fR=(.235*z,-.11*z,0,20,0)) if STAR==2 else dict(hips=(0,-.018,0),turn=(2,10,0),spine=(4,4,0),head=(0,0,0),R=(.55,-.62,.36),L=(.55,-.72,.16),Rp=(1,-.2,-.5),Lp=(1,-.2,-.5),Ra=(.1,.2,1),La=(.1,.2,1),Rg=(.12,),Lg=(.12,),fL=(.205,-.02,0,14,0),fR=(.205,.03,0,14,0))
    M=Mover(P,ch,st)
    def b(k=1,n=1):
        def f(u,v):w=S_(tau*u*n);v['hips'][1]-=.006*z*k*(1+w);v['spine'][0]-=1.8*w*k;v['spine'][2]+=1.2*S_(tau*u)*k;v['R'][1]+=.025*w*k;v['L'][1]+=.025*S_(tau*u*n-.6)*k;v['Rg'][0]+=.10*S_(tau*u*n-1);v['Lg'][0]+=.10*S_(tau*u*n-2)
        return f
    C['idle']=(5.4,[(0,{}),(.3,dict(head=(6,-16,3),spine=(st['spine'][0],-7,1))),(.5,dict(head=(9,-14,2))),(.72,dict(head=(6,20,-3),spine=(st['spine'][0]-2,3,-1))),(1,{})],b(1,2),True)
    def walk(u,v):   # rolls from side to side; each foot comes up heel first, as if it were being pulled
        sd,duty=.44*z,.64
        for q,ph in (('L',0.),('R',.5)):
            t=(u+ph)%1
            if t<duty:k=t/duty;v['f'+q]=np.array([.205*z,sd*(.5-k),0,12,30*ss(k,.70,1.)])
            else:k=(t-duty)/(1-duty);v['f'+q]=np.array([(.205+.05*S_(np.pi*k))*z,sd*(-.5+ss(k,0,1)),.13*z*S_(np.pi*k)**1.1,12,30*(1-k)**1.5+8*S_(np.pi*k)])
        a=np.cos(tau*u);r=np.cos(tau*(u-.32));v['hips']=np.array([.050*z*r,(-.055+.022*np.cos(2*tau*(u-.05)))*z,.0]);v['turn']=np.array([5,-9*a,-6*r]);v['spine']=np.array([st['spine'][0]+3+2*S_(2*tau*u),18*a,8*r]);v['head']=np.array([9 if STAR==2 else 2,-3*a,-1.5*r]);v['L']=np.array([.40,-.80,.10-.42*a]);v['R']=np.array([.40,-.80,.10+.42*a])
    C['walk']=(1.25,[(0,{})],walk,True)
    def swipe(s):   # he drags a hand up out of the ground, and the roots come up with it wherever he points
        A,B=('R','L') if s>0 else ('L','R')
        return (1.15,[(0,{}),(.26,dict(hips=(.03*s*-1*z,-.13*z,.02*z),turn=(8,-22*s,0),spine=(26,-20*s,-8*s),head=(4,16*s,0),**{A:(.55,-.92,.10),A+'g':(.75,),B:(.55,-.45,.30)})),(.36,dict(hips=(.0,-.14*z,.03*z),turn=(8,-20*s,0),spine=(28,-16*s,-8*s),**{A:(.40,-.90,.36),A+'g':(.85,)})),
          (.47,dict(hips=(.01*s*z,.0,.06*z),turn=(-2,12*s,0),spine=(-6,20*s,6*s),head=(-4,-8*s,0),**{A:(.18,.52,.80),A+'g':(.0,),A+'a':(.1,1,-.2),B:(.60,-.60,-.20)})),(.60,dict(hips=(.01*s*z,-.01*z,.05*z),turn=(-2,10*s,0),spine=(-5,17*s,5*s),head=(0,-6*s,0),**{A:(.20,.44,.80),A+'g':(.05,),A+'a':(.1,1,-.1),B:(.56,-.62,-.16)})),(1,{})],None,False)
    C['attack']=swipe(1);C['attack2']=swipe(-1)
    C['attack3']=(1.15,[(0,{}),(.32,dict(hips=(0,.0,-.06*z),turn=(-6,0,0),spine=(-16,0,0),head=(-8,0,0),R=(.45,.85,-.05),L=(.45,.85,-.05),Rg=(.6,),Lg=(.6,),Rp=(1,.3,-.3),Lp=(1,.3,-.3))),(.38,dict(R=(.45,.87,-.08),L=(.45,.87,-.08))),(.47,dict(hips=(0,-.22*z,.06*z),turn=(14,0,0),spine=(38,0,0),head=(-6,0,0),R=(.18,-.42,.84),L=(.18,-.42,.84),Rg=(.7,),Lg=(.7,))),(.62,dict(hips=(0,-.21*z,.06*z),turn=(14,0,0),spine=(36,0,0),head=(-2,0,0),R=(.18,-.46,.80),L=(.18,-.46,.80),Rg=(.7,),Lg=(.7,))),(1,{})],None,False)
    C['attack4']=(1.1,[(0,{}),(.30,dict(hips=(-.07*z,.02*z,-.03*z),turn=(-6,4,8),spine=(2,-4,-10),head=(6,0,0),fL=(.25*z,.20*z,.30*z,12,10),R=(.75,-.35,.2),L=(.75,-.25,.1))),(.37,dict(fL=(.25*z,.22*z,.32*z,12,6),hips=(-.07*z,.025*z,-.02*z))),(.45,dict(hips=(.04*z,-.10*z,.08*z),turn=(8,-6,-4),spine=(22,-6,4),head=(8,0,0),fL=(.25*z,.26*z,0,12,0),R=(.7,-.7,-.1),L=(.7,-.7,-.1),fR=(.205*z,-.11*z,0,20,14))),(.60,dict(hips=(.04*z,-.09*z,.07*z),turn=(7,-6,-4),spine=(19,-6,4),fL=(.25*z,.26*z,0,12,0),fR=(.205*z,-.11*z,0,20,14))),(.82,dict(fL=(.24*z,.16*z,.04*z,12,0),fR=(.205*z,-.11*z,0,20,2))),(1,{})],None,False)
    def quake(a,b_,k):
        def f(u,v):w=ss(u,a,a+.05)*(1-ss(u,b_,b_+.08));v['spine']=v['spine']+[1.6*k*w*S_(u*150),0,1.4*k*w*S_(u*123)]
        return f
    C['cast']=(1.8,[(0,{}),(.20,dict(hips=(0,.01*z,-.03*z),turn=(-4,0,0),spine=(-14,0,0),head=(-14,0,0),R=(.75,.45,.15),L=(.75,.45,.15),Rg=(0,),Lg=(0,))),(.36,dict(hips=(0,-.36*z,.02*z),turn=(12,0,0),spine=(46,0,0),head=(-4,0,0),R=(.24,-.86,.52),L=(.24,-.86,.52),Rg=(.5,),Lg=(.5,),fL=(.27*z,.13*z,0,24,0),fR=(.27*z,-.10*z,0,30,20))),(.44,dict(hips=(0,-.38*z,.02*z),turn=(12,0,0),spine=(50,0,0),head=(6,0,0),R=(.24,-.90,.50),L=(.24,-.90,.50),Rg=(.8,),Lg=(.8,),fL=(.27*z,.13*z,0,24,0),fR=(.27*z,-.10*z,0,30,20))),
      (.60,dict(hips=(0,-.30*z,-.03*z),turn=(6,0,0),spine=(30,0,0),head=(-16,0,0),R=(.34,-.72,.66),L=(.34,-.72,.66),Rg=(1.,),Lg=(1.,),fL=(.27*z,.13*z,0,24,0),fR=(.27*z,-.10*z,0,30,18))),(.76,dict(hips=(0,-.22*z,-.02*z),spine=(26,0,0),head=(-8,0,0),fL=(.25*z,.11*z,0,16,0),fR=(.25*z,-.11*z,0,24,8))),(1,{})],quake(.36,.62,1.3),False)
    C['hit']=(.5,[(0,{}),(.25,dict(hips=(.02*z,-.03*z,-.07*z),turn=(-4,-8,3),spine=(-10,-16,8),head=(-12,-14,8),R=(.65,-.55,.35),L=(.7,-.5,.3))),(1,{})],None,False)
    C['hit2']=(.55,[(0,{}),(.28,dict(hips=(-.02*z,-.09*z,-.03*z),turn=(5,8,-4),spine=(30,14,-8),head=(20,10,-8),R=(.5,-.6,.5),L=(.45,-.5,.55))),(1,{})],None,False)
    C['salute']=(2.4,[(0,{}),(.34,dict(hips=(0,-.12*z,-.02*z),turn=(8,0,0),spine=(38,0,0),head=(22,0,0),R=(.30,-.80,.50),L=(.30,-.80,.50))),(.62,dict(hips=(0,-.12*z,-.02*z),turn=(8,0,0),spine=(39,0,0),head=(24,0,0),R=(.30,-.80,.50),L=(.30,-.80,.50))),(1,{})],None,False)
    C['display']=(2.8,[(0,{}),(.16,dict(hips=(0,-.14*z,0),spine=(30,0,0),head=(14,0,0),R=(.35,-.85,.3),L=(.35,-.85,.3),Rg=(.8,),Lg=(.8,))),(.36,dict(hips=(0,.02*z,-.02*z),turn=(-5,0,0),spine=(-18,0,0),head=(-20,0,0),R=(.80,.66,.10),L=(.80,.66,.10),Rg=(0,),Lg=(0,),Rp=(1,-.4,-.4),Lp=(1,-.4,-.4))),(.68,dict(hips=(0,.02*z,-.02*z),turn=(-5,0,0),spine=(-17,6,0),head=(-18,8,0),R=(.84,.60,.12),L=(.76,.70,.10),Rg=(0,),Lg=(0,))),(1,{})],quake(.38,.66,1.),False)
    C['taunt']=(2.,[(0,{}),(.24,dict(turn=(0,-12,0),spine=(6,-8,0),head=(2,14,0),L=(.12,-.05,.90),Lg=(.1,),La=(.1,-1,.2))),(.40,dict(L=(.10,.02,.72),Lg=(.9,),La=(.1,1,.2),spine=(6,-8,0),head=(2,12,0))),(.54,dict(L=(.12,-.05,.90),Lg=(.1,),La=(.1,-1,.2))),(.70,dict(L=(.10,.02,.70),Lg=(.95,),La=(.1,1,.2),head=(6,10,0))),(1,{})],None,False)
    C['watch']=(3.4,[(0,{}),(.2,dict(spine=(st['spine'][0],-20,2),head=(4,-34,3))),(.42,dict(spine=(st['spine'][0],-20,2),head=(2,-36,3))),(.64,dict(spine=(st['spine'][0],18,-2),head=(4,36,-3))),(.84,dict(spine=(st['spine'][0],18,-2),head=(3,36,-3))),(1,{})],b(1,1),False)
    lie=dict(hips=(0,-.83*z if STAR==2 else -.335,.06*z),turn=(84,0,4),spine=(6,6,0),head=(6,18,0) if STAR==1 else (76,20,0),grip=(0,),R=(.55,.55,.10),L=(.70,.10,.12),Rg=(.3,),Lg=(.3,))
    C['death']=(2.,[(0,{}),(.14,dict(hips=(0,.0,-.08*z),turn=(-6,0,0),spine=(-20,6,4),head=(-24,8,6),R=(.8,.2,.2),L=(.8,.1,.2),Rg=(0,),Lg=(0,))),(.36,dict(hips=(0,-.46*z,-.02*z),turn=(8,0,0),spine=(22,-4,0),head=(18,0,0),R=(.4,-.8,.3),L=(.4,-.8,.3),fL=(.24*z,.02*z,0,16,40),fR=(.24*z,-.16*z,0,20,55))),(.46,dict(hips=(0,-.44*z,-.02*z),turn=(4,0,0),spine=(8,4,0),head=(-10,0,0),R=(.45,-.45,.6),fL=(.24*z,.02*z,0,16,40),fR=(.24*z,-.16*z,0,20,55),grip=(1,))),(.66,{**lie,'hips':(0,lie['hips'][1]+.05*z,.05*z)}),(.72,{**lie,'hips':(0,lie['hips'][1]+.02*z,.05*z),'spine':(2,6,0)}),(.80,lie),(1,{**lie,'Rg':(.8,),'Lg':(.8,)})],None,False)
else:
    class Tree(Mover):   # trunk (nod,turn,lean) spread up the trunk; HR HL a hand from where it rests (out, forward, lift, knuckles down); claw how far the fingers close; roots how high they ripple; fly turns the spirits
        BASE=dict(hips=(0,0,0),trunk=(0,0,0),head=(0,0,0),jaw=(0,),crown=(0,0,0),HR=(0,0,0,0),HL=(0,0,0,0),claw=(0,),roots=(0,),wave=(0,),fly=(0,),rise=(0,))
        def __init__(s,P,chains=(),stand={}):s.P=P;s.J=P.J;s.UP=P.UP;s.chains=list(chains);s.stand={**s.BASE,**stand};s.kids=[b for b in P.B if b not in {q for c in s.chains for q in c['bones']}]
        def solve(s,v):
            J=s.J;G={'root':np.eye(3)};X={'root':np.zeros(3)};at=lambda n:X[s.UP[n]]+G[s.UP[n]]@(J[n]-J[s.UP[n]])
            def put(n,R):X[n]=at(n);G[n]=R
            T=eu(v['trunk']);G['hips']=part(T,.22);X['hips']=J['hips']+v['hips'];put('trunk_1',part(T,.55));put('trunk_2',T);put('head',T@eu(v['head']));put('jaw',G['head']@eu((float(v['jaw'][0]),0,0)));cr=eu(v['crown']);put('crown',T@part(cr,.4))
            for n in 'abcdef':put(f'branch_{n}_1',G['crown']@part(cr,.5));put(f'branch_{n}_2',G[f'branch_{n}_1']@part(cr,.8))
            for S,m in (('R',-1),('L',1)):
                a,b,c=[J[f'arm_{S}_0{i}'] for i in (1,2,3)];h=v['H'+S];X[f'arm_{S}_01']=A=X['hips']+G['hips']@(a-J['hips']);to=c+np.array([h[0]*m,h[2],h[1]]);u0,f0=b-a,c-b;la,lb=np.linalg.norm(u0),np.linalg.norm(f0);r=to-A;d=np.clip(np.linalg.norm(r),.2,(la+lb)*.995);n=n_(r);q=np.array([m*.55,1.,-.1]);q=n_(q-n*(q@n));x=(d*d+la*la-lb*lb)/(2*d);y=np.sqrt(max(0,la*la-x*x));e=n*x+q*y;W=n*d;n0=n_(c-a);q0=n_(u0-n0*(u0@n0));h0,h1=np.cross(q0,n0),np.cross(q,n);G[f'arm_{S}_01']=carry(u0,h0,e,h1);G[f'arm_{S}_02']=carry(f0,h0,W-e,h1);X[f'arm_{S}_02']=A+e;X[f'arm_{S}_03']=A+W;Rh=Rt.from_euler('YX',[np.degrees(np.arctan2(n[0]*m,max(n[2],.05))-np.arctan2(n0[0]*m,n0[2]))*m*.6,h[3]],degrees=True).as_matrix();G[f'arm_{S}_03']=Rh
                for i in range(5):
                    k=float(v['claw'][0]);w=J[f'claw_{S}_{i}_2']-J[f'claw_{S}_{i}_1'];ax=n_(np.cross([0,1.,0],w));put(f'claw_{S}_{i}_1',Rh@Rt.from_rotvec(ax*np.radians(26*k)).as_matrix());put(f'claw_{S}_{i}_2',G[f'claw_{S}_{i}_1']@Rt.from_rotvec(ax*np.radians(48*k)).as_matrix())
            for k in range(8):
                p=J[f'root_{k}_1'];d=n_(p*[1,0,1]);ax=np.cross([0,1.,0],d);w=float(v['roots'][0])*(.55+.45*S_(tau*float(v['wave'][0])+k*2.1));flat=part(G['hips'].T,.75);put(f'root_{k}_1',G['hips']@flat@Rt.from_rotvec(-ax*np.radians(9*w)).as_matrix());put(f'root_{k}_2',G[f'root_{k}_1']@Rt.from_rotvec(ax*np.radians(24*w)).as_matrix())
            for k in range(4):
                f=float(v['fly'][0]);G[f'orbit_{k}']=eu((9*S_(tau*(f*2+k*.27))*1.,f*360 if k%2==0 else f*360,7*S_(tau*(f*2+k*.4))));X[f'orbit_{k}']=J[f'orbit_{k}'].copy();put(f'spirit_{k}',G[f'orbit_{k}']@eu((10*S_(tau*(f*3+k*.3)),0,12*S_(tau*(f*2+k*.6)))))
            for n in s.kids:
                if n not in G:put(n,G[s.UP[n]])
            return G,X
    M=Tree(P,[dict(bones=['beard_1','beard_2'],tip=J['beard_2']+[0,-.25,.04],k=[150,90],c=6,g=3,lim=[20,28])],dict(trunk=(3,0,0)))
    def br(n=1,k=1,go=0.):
        def f(u,v):w=S_(tau*u*n);v['trunk']=v['trunk']+[1.0*w*k,0,1.4*S_(tau*u)*k];v['crown']=v['crown']+[1.8*S_(tau*u*n-.7)*k,1.5*S_(tau*u)*k,2.6*S_(tau*u-.6)*k];v['roots']=v['roots']+.28*k;v['wave']=v['wave']+u*n;v['fly']=v['fly']+go*S_(tau*u);v['claw']=v['claw']+.10*(1+S_(tau*u*n))*k
        return f
    C['idle']=(6.,[(0,{}),(.28,dict(head=(2,-7,0),trunk=(2,-5,-1))),(.50,dict(head=(3,-6,0),trunk=(2,-5,-1),HR=(.02,.05,.0,0))),(.72,dict(head=(2,8,0),trunk=(3,6,1))),(1,{})],br(2,1,.07),True)
    def walk(u,v):   # one hand reaches and bites while the other hauls
        sd,duty=.52,.62
        for q,ph in (('L',0.),('R',.5)):
            t=(u+ph)%1
            if t<duty:k=t/duty;v['H'+q]=np.array([.02,sd*(.5-k)+.02,0,0])
            else:k=(t-duty)/(1-duty);v['H'+q]=np.array([.02+.07*S_(np.pi*k),sd*(-.5+ss(k,0,1))+.02,.26*S_(np.pi*k)**1.1,-18*S_(np.pi*k)+14*S_(np.pi*k)*k])
        a=np.cos(tau*u);r=np.cos(tau*(u-.30));v['hips']=np.array([.03*r,.012*np.cos(2*tau*u)+.01,.05*np.cos(2*tau*(u-.12))]);v['trunk']=np.array([10+3.5*np.cos(2*tau*(u-.12)),-8*a,-4*r]);v['head']=np.array([-5,5*a,2*r]);v['crown']=np.array([-5*np.cos(2*tau*(u-.28)),6*np.cos(tau*(u-.1)),6*np.cos(tau*(u-.45))]);v['roots']=np.array([.9]);v['wave']=np.array([2*u]);v['fly']=np.array([.05*S_(tau*u)-.03]);v['claw']=np.array([.25])
    C['walk']=(1.5,[(0,{})],walk,True)
    def slap(s):
        A,B='HL' if s>0 else 'HR','HR' if s>0 else 'HL'
        return (1.2,[(0,{}),(.30,dict(hips=(-.04*s,.02,-.06),trunk=(-9,-13*s,-6*s),head=(-2,8*s,0),jaw=(5,),crown=(-10,-6*s,-8*s),claw=(-.3,),fly=(-.03,),**{A:(.10,.05,.92,-42)})),(.37,dict(**{A:(.10,.09,.98,-40)},trunk=(-10,-14*s,-6*s))),(.46,dict(hips=(.03*s,-.01,.10),trunk=(17,10*s,4*s),head=(4,-6*s,0),jaw=(9,),crown=(6,4*s,4*s),claw=(.25,),roots=(1.2,),**{A:(-.10,.34,.0,6)})),(.60,dict(hips=(.02*s,-.01,.08),trunk=(14,9*s,3*s),crown=(14,5*s,6*s),claw=(.45,),roots=(.5,),**{A:(-.10,.34,.0,4)})),(.80,dict(crown=(-4,0,0),**{A:(-.04,.16,.10,-6)})),(1,{})],br(1,.5),False)
    C['attack']=slap(1);C['attack2']=slap(-1)
    C['attack3']=(1.25,[(0,{}),(.32,dict(hips=(0,.05,-.12),trunk=(-15,0,0),head=(-4,0,0),jaw=(10,),crown=(-16,0,0),claw=(-.3,),HL=(.06,-.05,.85,-44),HR=(.06,-.05,.85,-44))),(.38,dict(hips=(0,.05,-.12),HL=(.06,-.02,.90,-42),HR=(.06,-.02,.90,-42),trunk=(-16,0,0))),(.47,dict(hips=(0,-.02,.12),trunk=(22,0,0),head=(-4,0,0),jaw=(14,),crown=(8,0,0),claw=(.3,),roots=(1.8,),HL=(-.12,.30,0,6),HR=(-.12,.30,0,6))),(.62,dict(hips=(0,-.02,.10),trunk=(18,0,0),crown=(18,0,0),claw=(.5,),roots=(.6,),HL=(-.12,.30,0,4),HR=(-.12,.30,0,4))),(.82,dict(HL=(-.04,.14,.08,0),HR=(-.04,.14,.05,0),crown=(-5,0,0))),(1,{})],br(1,.4),False)
    C['attack4']=(1.15,[(0,{}),(.28,dict(hips=(0,0,-.05),trunk=(-10,-24,0),crown=(-8,-14,-6),head=(0,10,0))),(.46,dict(hips=(0,0,.07),trunk=(16,24,6),crown=(18,22,12),head=(2,-8,0),jaw=(8,),fly=(.05,),roots=(1.,))),(.60,dict(trunk=(12,18,4),crown=(4,20,8),fly=(.06,))),(.80,dict(crown=(-7,-6,-4),trunk=(3,-2,0))),(1,{})],br(1,.5),False)
    def shake(a,b_,k):
        def f(u,v):w=ss(u,a,a+.05)*(1-ss(u,b_,b_+.08));v['crown']=v['crown']+[3*k*w*S_(u*110),2*k*w*S_(u*90),3*k*w*S_(u*101)];v['trunk']=v['trunk']+[.7*k*w*S_(u*140),0,.6*k*w*S_(u*117)];v['roots']=v['roots']+1.2*w;v['wave']=v['wave']+3*u
        return f
    C['cast']=(1.9,[(0,{}),(.20,dict(hips=(0,.03,-.08),trunk=(-10,0,0),head=(-6,0,0),crown=(-14,0,0),HL=(.10,.05,.55,-34),HR=(.10,.05,.55,-34),claw=(-.4,),fly=(-.04,))),(.35,dict(hips=(0,-.05,.08),trunk=(18,0,0),head=(-2,0,0),crown=(10,0,0),HL=(-.04,.22,-.10,16),HR=(-.04,.22,-.10,16),claw=(.9,),jaw=(4,),fly=(.0,))),(.46,dict(hips=(0,-.06,.09),trunk=(21,0,0),HL=(-.04,.22,-.13,18),HR=(-.04,.22,-.13,18),claw=(1.,))),(.60,dict(hips=(0,.03,-.05),trunk=(-7,0,0),head=(-6,0,0),jaw=(20,),crown=(-14,0,0),HL=(-.02,.12,-.06,10),HR=(-.02,.12,-.06,10),claw=(1.,),fly=(.12,))),(.76,dict(trunk=(-4,0,0),jaw=(16,),head=(-4,0,0),fly=(.14,),HL=(-.01,.06,.0,4),HR=(-.01,.06,.0,4),claw=(.5,))),(1,{})],shake(.34,.74,1.),False)
    C['hit']=(.5,[(0,{}),(.25,dict(hips=(.01,0,-.05),trunk=(-7,-7,3),head=(-3,-6,0),crown=(-11,-9,6),jaw=(6,),roots=(.8,))),(.6,dict(crown=(6,4,-3))),(1,{})],None,False)
    C['hit2']=(.6,[(0,{}),(.27,dict(hips=(-.01,0,-.03),trunk=(-3,9,-7),head=(4,8,0),crown=(-5,10,-12),jaw=(8,),roots=(.8,))),(.62,dict(crown=(4,-4,6))),(1,{})],None,False)
    C['salute']=(2.4,[(0,{}),(.35,dict(trunk=(17,0,0),head=(6,0,0),crown=(12,0,0),HL=(-.10,.02,0,0),HR=(-.10,.02,0,0))),(.62,dict(trunk=(17,0,0),head=(6,0,0),crown=(10,0,0),HL=(-.10,.02,0,0),HR=(-.10,.02,0,0))),(1,{})],br(1,.4),False)
    C['display']=(3.,[(0,{}),(.18,dict(hips=(0,-.04,.03),trunk=(12,0,0),crown=(10,0,0),claw=(.7,))),(.38,dict(hips=(0,.05,-.10),trunk=(-10,0,0),head=(-6,0,0),jaw=(20,),crown=(-12,0,0),HL=(.26,-.10,1.12,-60),HR=(.26,-.10,1.12,-60),claw=(-.5,),fly=(.06,))),(.68,dict(hips=(0,.05,-.10),trunk=(-9,3,0),head=(-6,2,0),jaw=(18,),crown=(-10,0,0),HL=(.28,-.10,1.16,-60),HR=(.28,-.10,1.06,-60),claw=(-.3,),fly=(.14,))),(1,{})],shake(.36,.66,.8),False)
    C['taunt']=(2.,[(0,{}),(.25,dict(trunk=(10,0,0),head=(2,-5,0),jaw=(12,),HL=(-.05,.22,.42,-20),claw=(-.2,))),(.42,dict(trunk=(8,0,0),HL=(-.10,.05,.46,-20),claw=(1.,),jaw=(6,))),(.58,dict(HL=(-.05,.24,.42,-20),claw=(-.2,),jaw=(14,),trunk=(11,0,0))),(.75,dict(HL=(-.10,.05,.40,-16),claw=(1.,))),(1,{})],br(1,.6),False)
    C['watch']=(3.6,[(0,{}),(.22,dict(trunk=(2,-22,0),head=(0,-12,0))),(.44,dict(trunk=(2,-22,0),head=(0,-12,0))),(.66,dict(trunk=(2,22,0),head=(0,12,0))),(.84,dict(trunk=(2,22,0),head=(0,12,0))),(1,{})],br(2,.8,.05),False)
    fall=dict(hips=(.10,-.10,.0),trunk=(12,-10,72),head=(6,0,0),crown=(6,0,12),HL=(.25,.0,.0,10),HR=(-.15,.10,.0,20),claw=(.9,),roots=(1.6,),jaw=(12,),fly=(.42,))
    C['death']=(2.1,[(0,{}),(.14,dict(hips=(0,.02,-.07),trunk=(-12,6,-6),head=(-6,0,0),jaw=(18,),crown=(-16,8,-8),HR=(.05,.05,.40,-30),fly=(.05,),claw=(-.3,))),(.34,dict(hips=(0,-.03,.05),trunk=(14,-4,-6),crown=(16,0,-6),jaw=(8,),HR=(.0,.20,0,0),fly=(.12,))),(.48,dict(trunk=(6,-6,14),crown=(-4,0,-8),jaw=(18,),HR=(.0,.20,0,0),fly=(.2,),roots=(1.,))),(.66,{**fall,'crown':(4,0,-14)}),(.72,{**fall,'trunk':(12,-10,68)}),(.80,fall),(1,fall)],None,False)
run(tag,M,C,sys.argv[2].split(',') if len(sys.argv)>2 else None)
