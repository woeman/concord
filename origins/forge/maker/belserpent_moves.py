# How the Serpent of Bel's Temple moves: the man leans and strikes from the waist while the snakes under him ripple, and each snake with a head looks and bites for itself.
# python belserpent_moves.py STAR [clip,clip]     (after belserpent.py)
import sys,os,json,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from laid import *
from move import Mover,write,run,n_ as unit
from scipy.spatial.transform import Rotation as Rt
STAR=int(sys.argv[1]);tag=f'bl{STAR}';K=pickle.load(open(tag+'-line.pkl','rb'));sn=np.sin;KEEP=set(K['keep'])
class Body:pass
P=Body();P.J={k:np.asarray(v,float) for k,v in K['full']['J'].items()};P.UP=K['full']['UP'];P.B=K['full']['B'];J=P.J
TV=Vine(**K['trunk']);NK=[Vine(**k) for k in K['necks']];VS=[TV]+NK;LEN=[]
for v in VS:v.J=J;LEN.append(np.r_[0,np.cumsum(np.linalg.norm(np.diff(v.base,axis=0),axis=1))])
RAD=[np.interp(np.linspace(0,1,len(v.base)),np.linspace(0,1,len(r)),r) for v,r in zip(VS,K['rad'])];HIP=J['hips'];n_h=len(NK)
def back(R):e=Rt.from_matrix(R).as_euler('YXZ',degrees=True);return np.array([e[1],e[0],-e[2]])
class Snaky(Mover):
    BASE={**Mover.BASE,'wave':(0,0),'tail':(0,0,0),'lie':(0,),**{f'h{i}':(0,)*7 for i in range(n_h)}}
    def solve(s,v):
        G,X=super().solve(v);Gh,Xh=G['hips'],X['hips'];a,ph=v['wave']
        for i,(V,sb) in enumerate(zip(VS,LEN)):
            B0,O0=V.base,V.out;g=V.grip[:,None];P_=B0+g*((B0-HIP)@Gh.T+Xh-B0);O=unit(O0*(1-g)+(O0@Gh.T)*g);L=sb[-1];w=sn(sb*5.2+ph*(1 if i else 1)+i*1.7);T=unit(np.gradient(P_,axis=0));side=unit(np.cross(T,O));env=(1-V.grip)*(smooth(sb,0,.5) if i==0 else 1.)
            low=1-smooth(B0[:,1],.25,.55);P_=P_+side*(a*w*env*low)[:,None]
            if i==0:
                tl=(1-smooth(sb,.0,L*.34))[:,None];P_=P_+tl*v['tail']+np.outer(tl[:,0]**1.5*sn(ph*1.+sb*3),[a*1.3,a*.5,0]);hd=Gh@(V.head-HIP)+Xh-V.head;lk=back(Gh@eu(V.look))-V.look;V.pose(G,X,hd,lk,lambda *_:(fl(P_,i),O))
            else:
                h=v[f'h{i-1}'].copy();up=(smooth(np.arange(len(sb))/len(sb),.45,1.)*(1-V.grip))[:,None];y=V.head[1]+h[1];h[1]=.13+np.logaddexp(0,(y-.13)/.04)*.04-V.head[1];P_=P_+up*h[:3]*[.55,.62,.45];V.pose(G,X,h[:3],h[3:6],lambda *_:(fl(P_,i),O),float(h[6])+REST)
        for b in P.B:
            if b not in G:u=s.UP[b];G[b]=G[u];X[b]=X[u]+G[u]@(J[b]-J[u])
        return G,X
    def clip(s,*a,**k):c=super().clip(*a,**k);c['rot']={b:q for b,q in c['rot'].items() if b in KEEP};return c
def fl(Q,i):r=RAD[i]-.016;Q=Q.copy();Q[:,1]=r+np.logaddexp(0,(Q[:,1]-r)/.02)*.02-.0139*np.exp(-((Q[:,1]-r)/.03)**2);return Q      # nothing sinks into the ground
REST={1:0.,2:5.,3:8.}[STAR]
arm=dict(R=(.36,-.86,.12),L=(.36,-.86,.12),Rp=(.7,-.3,-1),Lp=(.7,-.3,-1),Ra=(.15,-.15,1),La=(.15,-.15,1),Rg=(.28,),Lg=(.28,)) if STAR>1 else dict(R=(.40,-.82,.02),L=(.40,-.82,.02))
if STAR==3:arm.update(R=(.52,-.80,.16),L=(.52,-.80,.16),Rg=(.22,),Lg=(.22,))
S=dict(spine=({1:0,2:2,3:5}[STAR],0,0),head=({1:3,2:4,3:6}[STAR],{1:8,2:6,3:0}[STAR],0),grip=(0,),**arm);M=Snaky(P,[],S);C={};k_={1:.55,2:1.,3:1.}[STAR]
def alive(n=1,a=1.):
    def f(u,v):
        w=sn(tau*u*n);v['hips']=v['hips']+A_([.012*sn(tau*u*n+1.),.010*w,.010*sn(tau*u*n+.4)])*a*k_;v['spine']=v['spine']+A_([-1.6*w,1.2*sn(tau*u*n+.8),.8*sn(tau*u*n+2)])*a*k_;v['head']=v['head']+A_([.8*w,1.6*sn(tau*u*n-.6),0])*a*k_;v['wave']=A_([v['wave'][0]+.016*a*k_,v['wave'][1]+tau*u*n])
        for i in range(n_h):p=i*2.3+1.;h=v[f'h{i}'];h[:3]+=A_([sn(tau*u*n+p),.8*sn(tau*u*n+p+1.4),sn(tau*u*n+p+2.5)])*.034*a*k_;h[3:6]+=A_([3*sn(tau*u*n+p+.6),5*sn(tau*u*n+p-.7),2.*sn(tau*u*n+p)])*a*k_;h[6]+=(3.*sn(tau*u*n+p-1.2)+2)*a*k_
        for q in ('R','L'):v[q]=v[q]+A_([.012*sn(tau*u*n+.5),0,.014*sn(tau*u*n+.9)])*a*(STAR>1)
    return f
hd=lambda **k:{f'h{i}':tuple(k[f'h{i}']) for i in range(n_h) if f'h{i}' in k}
C['idle']=(4.8,[(0,{}),(.30,{}),(.42,dict(head=({1:3,2:4,3:6}[STAR],-22,0),**hd(h0=(.02,.06,.05,0,-14,0,4)))),(.62,dict(head=({1:3,2:4,3:6}[STAR],-22,0),**hd(h0=(.02,.06,.05,0,-14,0,4),h1=(0,.05,.05,0,16,0,3)))),(.76,{}),(1,{})],alive(2),True)
def walk(u,v):
    w=sn(tau*u);v['wave']=A_([{1:.050,2:.060,3:.065}[STAR],tau*u*1.]);v['hips']=A_([.045*w,.018*np.cos(2*tau*u),.10]);v['turn']=A_([5,10*np.cos(tau*u),-4*w]);v['spine']=A_([9,-12*np.cos(tau*u),5*w]);v['head']=A_([3,0,0]);c=np.cos(tau*u)
    if STAR>1:v['R']=v['R']+A_([.02,.05,.24*c]);v['L']=v['L']+A_([.02,.05,-.24*c])
    for i in range(n_h):p=i*2.1;h=v[f'h{i}'];h[:3]+=A_([.06*sn(tau*u+p),-.05+.03*sn(2*tau*u+p),.12+.05*np.cos(tau*u+p)]);h[3:6]+=A_([-2,-8*np.cos(tau*u+p),4*sn(tau*u+p)]);h[6]+=5
C['walk']=(1.5,[(0,{})],walk,True)
bite=lambda i,x,y,z:hd(**{f'h{i}':(x,y,z,6,-NK[i].look[1]*.75,0,3)});open_=lambda i,x,y,z,j=34:hd(**{f'h{i}':(x,y,z,-14,-NK[i].look[1]*.7,0,j)})
rear={'h0':(-.06,.22,-.24,-10,-8,0,14)};reach={1:(-.26,.24,.52),2:(-.46,.20,.62),3:(-.58,.20,.70)}[STAR]
def snap(a,b,extra0={},extra1={}):      # the big snake beside him draws back and strikes
    return [(0,{}),(a,dict(**hd(h0=rear['h0']),**extra0)),(b-.03,dict(**open_(0,*[q*.72 for q in reach]),**extra1)),(b+.03,dict(**bite(0,*reach),**extra1)),(b+.13,dict(**bite(0,*[q*.96 for q in reach]),**extra1)),(1,{})]
if STAR==1:
    back_=dict(hips=(0,.02,-.10),spine=(-8,12,0),head=(2,0,0),turn=(0,8,0),tail=(-.05,.12,-.05));fwd=dict(hips=(0,-.05,.18),spine=(16,-14,0),turn=(4,-10,0),head=(-4,4,0),tail=(-.10,.05,-.12))
    C['attack']=(1.05,snap(.30,.44,back_,fwd),alive(1,.5),False)
    C['attack2']=(1.10,[(0,{}),(.30,dict(hips=(0,.03,-.20),spine=(-16,-18,0),turn=(-6,-10,0),head=(6,0,0),tail=(0,.1,-.1))),(.43,dict(hips=(-.02,-.10,.40),spine=(30,20,0),turn=(16,10,0),head=(12,0,0),tail=(-.1,.2,-.1))),(.54,dict(hips=(-.02,-.09,.36),spine=(26,18,0),turn=(14,9,0),head=(8,0,0))),(1,{})],alive(1,.4),False)      # the shoulder of a statue is a ram
    C['attack3']=(1.15,[(0,{}),(.28,dict(tail=(-.18,.30,-.16),hips=(.04,0,-.04),spine=(0,-20,0),head=(2,18,0))),(.44,dict(tail=(.42,.10,1.05),hips=(-.04,-.04,.06),spine=(8,26,0),turn=(0,12,0),head=(6,-10,0))),(.54,dict(tail=(.58,.02,1.10),hips=(-.04,-.04,.06),spine=(8,24,0),turn=(0,12,0))),(1,{})],alive(1,.5),False)      # the tail whips round in front
    C['attack4']=(1.25,snap(.34,.50,dict(hips=(0,.09,-.12),spine=(-14,0,0),head=(8,0,0),tail=(-.05,.25,0)),dict(hips=(0,-.14,.24),spine=(28,-4,0),turn=(8,0,0),head=(10,0,0),tail=(-.15,-.05,-.1))),alive(1,.4),False)
else:
    W=dict(tail=(-.05,.10,-.05));ld=1.
    C['attack']=(1.05,[(0,{}),(.28,dict(hips=(0,-.02,-.10),turn=(0,-16,0),spine=(0,-34,3),R=(.50,-.24,-.40),Ra=(0,.4,1),Rp=(1,-.2,-.7),Rg=(1,),L=(.10,-.20,.62),Lg=(.7,),Lp=(1,-.5,-.2),head=(4,6,0),**W,**hd(h0=(-.03,.10,-.12,-6,0,0,8)))),(.42,dict(hips=(.0,-.08,.26),turn=(8,16,0),spine=(16,34,-3),R=(-.08,-.02,.97),Ra=(-.2,1,.1),Rp=(1,-.1,0),Rg=(1,),L=(.55,-.50,-.10),Lg=(.8,),head=(6,0,0),tail=(-.1,.05,-.1),**hd(h0=(-.10,.02,.22,0,-16,0,14)))),(.54,dict(hips=(0,-.08,.24),turn=(8,15,0),spine=(15,31,-3),R=(-.08,-.04,.93),Ra=(-.2,1,.1),Rp=(1,-.1,0),Rg=(1,),L=(.55,-.52,-.10),head=(6,0,0))),(1,{})],alive(1,.5),False)
    C['attack2']=(1.10,[(0,{}),(.27,dict(hips=(0,-.02,-.08),turn=(0,14,0),spine=(0,32,-3),L=(.80,-.05,-.36),La=(0,.3,1),Lp=(1,-.1,-.7),Lg=(1,),R=(.12,-.25,.55),Rg=(.7,),head=(4,-4,0),**hd(h0=rear['h0']))),(.41,dict(hips=(0,-.08,.22),turn=(8,-16,0),spine=(16,-36,3),L=(-.10,-.05,.92),La=(-.4,.8,.2),Lp=(1,-.0,0),Lg=(1,),R=(.55,-.50,-.10),head=(6,2,0),**hd(h0=(-.10,.12,.10,-10,-14,0,30)))),(.52,dict(hips=(0,-.08,.22),turn=(8,-16,0),spine=(16,-34,3),L=(-.18,-.12,.86),La=(-.4,.8,.2),Lg=(1,),**bite(0,*reach))),(.62,dict(**bite(0,*[q*.95 for q in reach]))),(1,{})],alive(1,.5),False)      # a hook, and the snake behind it
    side=dict(h1=(.10,.14,-.12,-10,8,0,14),h2=(-.10,.12,-.12,-10,-8,0,14));f1=(.36,-.16,.78,8,14,0,3);f2=(-.42,-.28,.82,8,-12,0,3)
    C['attack3']=(1.15,[(0,{}),(.30,dict(hips=(0,.03,-.10),spine=(-8,0,0),head=(8,0,0),R=(.72,-.30,-.10),L=(.72,-.30,-.10),Rg=(.05,),Lg=(.05,),**hd(h0=rear['h0'],**side))),(.42,dict(hips=(0,-.05,.12),spine=(14,0,0),head=(2,0,0),R=(.60,-.30,.60),L=(.60,-.30,.60),Rg=(.1,),Lg=(.1,),**hd(h0=[q*.75 for q in reach]+[-14,-26,0,34],h1=[q*.75 for q in f1[:3]]+[-10,14,0,34],h2=[q*.75 for q in f2[:3]]+[-10,-12,0,34]))),(.48,dict(hips=(0,-.05,.13),spine=(14,0,0),R=(.60,-.32,.60),L=(.60,-.32,.60),Rg=(.7,),Lg=(.7,),**hd(h0=list(reach)+[6,-28,0,3],h1=f1,h2=f2))),(.58,dict(**hd(h0=[q*.95 for q in reach]+[6,-28,0,4],h1=f1,h2=f2))),(1,{})],alive(1,.5),False)      # every snake at once
    C['attack4']=(1.25,[(0,{}),(.32,dict(hips=(0,.07,-.10),turn=(-4,0,0),spine=(-20,0,0),head=(6,0,0),R=(.18,.86,.10),L=(.18,.86,.10),Ra=(-.6,.6,.2),La=(-.6,.6,.2),Rp=(1,.2,-.2),Lp=(1,.2,-.2),Rg=(1,),Lg=(1,),**W,**hd(h0=(0,.12,-.10,-8,0,0,10),**side))),(.47,dict(hips=(0,-.20,.24),turn=(14,0,0),spine=(38,0,0),head=(14,0,0),R=(.05,-.42,.84),L=(.05,-.42,.84),Ra=(-.6,.4,.6),La=(-.6,.4,.6),Rp=(1,.1,0),Lp=(1,.1,0),Rg=(1,),Lg=(1,),tail=(-.1,-.05,-.1),**hd(h0=(.06,-.12,.05,8,0,0,4)))),(.58,dict(hips=(0,-.19,.23),turn=(13,0,0),spine=(35,0,0),head=(12,0,0),R=(.05,-.42,.82),L=(.05,-.42,.82),Rg=(1,),Lg=(1,))),(1,{})],alive(1,.4),False)
up_=dict(h0=(-.12,.26,.06,-10,-18,0,22),h1=(.04,.26,.06,-10,12,0,22),h2=(-.04,.24,.06,-10,-10,0,22));low_=dict(h0=(-.10,-.20,.30,10,-20,0,4),h1=(.10,-.24,.34,12,12,0,4),h2=(-.10,-.26,.34,12,-12,0,4))
A3=dict(R=(.86,.34,.14),L=(.86,.34,.14),Ra=(0,.3,1),La=(0,.3,1),Rp=(.4,-1,-.4),Lp=(.4,-1,-.4),Rg=(0,),Lg=(0,)) if STAR>1 else {};A4=dict(R=(-.10,-.22,.72),L=(-.10,-.22,.72),Ra=(-.5,.8,.2),La=(-.5,.8,.2),Rp=(1,-.2,0),Lp=(1,-.2,0),Rg=(1,),Lg=(1,)) if STAR>1 else {}
C['cast']=(1.9,[(0,{}),(.24,dict(hips=(0,.10,-.06),turn=(-4,0,0),spine=(-12,0,0),head=(0,0,0),tail=(0,.30,0),**A3,**hd(**up_))),(.38,dict(hips=(0,.12,-.07),turn=(-5,0,0),spine=(-14,0,0),head=(0,0,0),tail=(.05,.34,0),**A3,**hd(**up_))),(.50,dict(hips=(0,-.14,.12),turn=(6,0,0),spine=(20,0,0),head=(2,0,0),tail=(.15,-.05,.1),**A4,**hd(**low_))),(.76,dict(hips=(0,-.13,.11),turn=(6,0,0),spine=(18,0,0),head=(2,0,0),tail=(.12,-.03,.1),**A4,**hd(**low_))),(1,{})],alive(2,.6),False)
C['hit']=(.55,[(0,{}),(.22,dict(hips=(.02,-.02,-.12),turn=(-5,8,3),spine=(-12,12,4),head=(-6,14,0),**hd(h0=(.04,.04,-.14,-8,10,0,16),h1=(0,.03,-.08,-6,0,0,12),h2=(0,.03,-.08,-6,0,0,12)))),(1,{})],None,False)
C['hit2']=(.55,[(0,{}),(.22,dict(hips=(-.04,-.04,-.08),turn=(3,-14,-4),spine=(12,-18,-6),head=(10,-14,0),**hd(h0=(-.10,-.05,-.08,6,-14,0,10),h1=(.05,-.04,-.05,0,8,0,10),h2=(-.05,-.04,-.05,0,-8,0,10)))),(1,{})],None,False)
Hy=float(HIP[1]);fall=dict(hips=(.14 if STAR==1 else .18,-(Hy-{1:.32,2:.33,3:.36}[STAR]),-.16),turn=(-20,10,58) if STAR>1 else (-12,10,42),spine=(8,6,18 if STAR>1 else 36),head=(-10,18,42),tail=(.0,-.70 if STAR<3 else -.8,.0),**(dict(R=(.35,-.45,.55),L=(.70,-.30,.25),Rg=(.1,),Lg=(.1,)) if STAR>1 else {}))
if STAR==3:fall.update(hips=(.02,-(Hy-.40),.10),turn=(62,-8,-10),spine=(16,0,-6),head=(58,20,10),R=(.75,-.10,.55),L=(.70,-.15,.60))      # the beam bears him down
C['death']=(2.0,[(0,{}),(.14,dict(hips=(0,.03,-.10),spine=(-14,0,0),head=(-14,0,0),**hd(h0=(0,.10,-.06,-14,0,0,30),h1=(0,.08,0,-14,0,0,30),h2=(0,.08,0,-14,0,0,30)))),(.34,dict(hips=(.05,-.18,-.06),turn=(-4,4,12) if STAR<3 else (14,0,-4),spine=(10,0,14) if STAR<3 else (20,0,-6),head=(16,0,10),**hd(h0=(.05,-.12,.05,4,0,0,16)))),(.60,dict(**fall,**hd(h0=(.10,-.80 if STAR>1 else -.52,.16,2,8,20,14),h1=(-.10,-.95 if STAR==2 else -1.2,.42,2,-14,-20,14),h2=(.12,-1.1 if STAR==2 else -1.35,.45,2,14,20,14)))),(.68,dict(hips=tuple(A_(fall['hips'])+[0,.02,0]))),(1,dict(**fall,**hd(h0=(.10,-.80 if STAR>1 else -.52,.16,2,8,20,8),h1=(-.10,-.95 if STAR==2 else -1.2,.42,2,-14,-20,8),h2=(.12,-1.1 if STAR==2 else -1.35,.45,2,14,20,8))))],None,False)
C['salute']=(2.4,[(0,{}),(.30,dict(hips=(0,-.02,.02),spine=(16,0,0),head=(14,0,0),**(dict(R=(-.12,-.18,.62),Ra=(-1,.3,.1),Rp=(1,-.3,0),Rg=(1,)) if STAR>1 else {}),**hd(h0=(-.05,-.14,.12,16,-18,0,0),h1=(0,-.12,.10,16,8,0,0),h2=(0,-.12,.10,16,-8,0,0)))),(.62,dict(hips=(0,-.02,.02),spine=(16,0,0),head=(14,0,0),**(dict(R=(-.12,-.18,.62),Ra=(-1,.3,.1),Rp=(1,-.3,0),Rg=(1,)) if STAR>1 else {}),**hd(h0=(-.05,-.14,.12,16,-18,0,0),h1=(0,-.12,.10,16,8,0,0),h2=(0,-.12,.10,16,-8,0,0)))),(1,{})],alive(1,.5),False)
C['display']=(2.6,[(0,{}),(.30,dict(hips=(0,.12,-.02),turn=(0,-8,0),spine=(-10,-10,0),head=(-4,8,0),tail=(-.05,.30,.05),**A3,**hd(**up_))),(.66,dict(hips=(0,.13,-.02),turn=(0,8,0),spine=(-11,10,0),head=(-4,-8,0),tail=(.05,.32,.05),**A3,**hd(**up_))),(1,{})],alive(2,.9),False)
C['taunt']=(2.0,[(0,{}),(.22,dict(hips=(0,-.04,.10),spine=(16,-10,0),head=(-4,8,0),**(dict(R=(.20,-.30,.80),Ra=(0,-.3,1),Rg=(0,)) if STAR>1 else {}),**hd(h0=(-.12,.06,.20,-6,-24,0,24)))),(.40,dict(hips=(0,-.04,.10),spine=(16,-10,0),head=(-4,8,0),**(dict(R=(.12,-.16,.56),Ra=(0,-.3,1),Rg=(1,)) if STAR>1 else {}),**hd(h0=(-.12,.06,.24,-6,-24,0,6)))),(.58,dict(hips=(0,-.04,.10),spine=(16,-10,0),head=(-4,8,0),**(dict(R=(.20,-.30,.80),Ra=(0,-.3,1),Rg=(0,)) if STAR>1 else {}),**hd(h0=(-.12,.06,.20,-6,-24,0,26)))),(1,{})],alive(2,.8),False)
C['watch']=(5.2,[(0,{}),(.18,dict(head=(2,30,0),spine=(1,12,0),**hd(h0=(.03,.05,.02,0,18,0,2)))),(.40,dict(head=(2,30,0),spine=(1,12,0),**hd(h1=(0,.05,.04,0,18,0,3)))),(.56,dict(head=(2,-30,0),spine=(1,-12,0),**hd(h0=(0,.04,.04,0,-26,0,2)))),(.80,dict(head=(2,-30,0),spine=(1,-12,0),**hd(h2=(0,.05,.04,0,-14,0,3)))),(1,{})],alive(2),True)
only=sys.argv[2].split(',') if len(sys.argv)>2 else None;run(tag,M,C,only,slide=[b for v in VS for b in v.names])
