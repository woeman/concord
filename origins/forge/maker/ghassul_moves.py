# How the Masked Dancer moves: python ghassul_moves.py STAR [clip,clip]     (after ghassul.py)
# Everything is a dance step: he throws paint from his hands, turns so the robe stands out, and at three stars the painted star wheels behind him.
import sys,os,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from move import *
STAR=int(sys.argv[1]);tag=f'g{STAR}';P=figure(tag);J=P.J;TAU=2*np.pi;sin,cos=np.sin,np.cos;sm=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));bell=lambda u,a,b,c,d:sm(u,a,b)*(1-sm(u,c,d))
LEGS=[(f'leg_{s}_01',f'leg_{s}_02',.105+.018*(STAR==1)) for s in 'LR']+[(f'leg_{s}_02',f'leg_{s}_03',.085+.022*(STAR==1)) for s in 'LR'];ch=[]
for i,an,tip in json.load(open(f'{tag}-hang.json')):ch.append({'with':('leg_L_01','leg_R_01',float(np.clip(.5+1.3*sin(an),0,1)),.80 if cos(an)>-.2 else .55)}|dict(bones=[f'robe_{i}_0',f'robe_{i}_1'],tip=tip,k=[120,60],c=8,g=6,r=.02,lim=[48,40],hit=LEGS))
if STAR>1:
    for S_ in 'LR':ch.append(dict(bones=[f'sleeve_{S_}'],tip=J[f'sleeve_{S_}']+[0,-.22,0],k=60,c=7,g=8,lim=55))
FL=[f'flake_{i}' for i in range(3)]
class Dancer(Mover):
    BASE={**Mover.BASE,'Rg':(.12,),'Lg':(.12,),'star':(0,0,0),'spin':(0,0,0),'drift':(0,0,0)}     # star: how far it has moved; spin: turn like a wheel, tip back, yaw; drift: how far the flakes have gone round, how high, 0
    def solve(s,v):
        G,X=super().solve(v)
        if STAR==3:
            h=X['hips']-s.J['hips'];w,t,y=v['spin'];G['star']=eu((-t,y,0))@Rt.from_rotvec([0,0,np.radians(w)]).as_matrix();X['star']=s.J['star']+v['star']+h*[.5,.5,.5]
            for i,n in enumerate(FL):G[n]=eu((0,v['drift'][0]*(1,-.8,1.2)[i],0));X[n]=s.J[n]+h*[.6,.3,.6]+[0,v['drift'][1]*(1,.8,1.1)[i],0]
        return G,X
up=lambda **k:k;W=.17 if STAR==1 else .20
if STAR==1:S=up(hips=(0,-.012,0),spine=(0,-2,0),head=(2,4,0),R=(.24,-.94,.10),L=(.24,-.94,.12),Ra=(0,-.2,1),La=(0,-.2,1),Rp=(.7,0,-1),Lp=(.7,0,-1),fL=(W-.03,.02,0,10,0),fR=(W-.03,-.02,0,14,0))
elif STAR==2:S=up(hips=(0,-.02,0),turn=(0,-4,0),spine=(1,2,0),head=(1,2,0),R=(.52,-.66,.44),L=(.52,-.66,.44),Ra=(-.5,.1,.5),La=(-.5,.1,.5),Rp=(.7,-.5,-.6),Lp=(.7,-.5,-.6),fL=(W,.05,0,14,0),fR=(W,-.05,0,22,0))
else:S=up(hips=(0,-.03,0),spine=(4,0,0),head=(-2,0,0),R=(.55,-.80,.24),L=(.55,-.80,.24),Ra=(-.3,-.2,1),La=(-.3,-.2,1),Rp=(.9,-.1,-.7),Lp=(.9,-.1,-.7),fL=(W+.02,.04,0,16,0),fR=(W+.02,-.04,0,20,0),Rg=(.25,),Lg=(.25,))
M=Dancer(P,ch,S);C={}
def float_(k=1.,n=1):      # breath, and the star rocking on its middle while his paint drifts round him
    def f(u,v):
        a=TAU*u*n;b=sin(a);v['hips'][1]+=.006*b*k;v['spine'][0]-=1.6*b*k;v['L'][1]+=.020*sin(a-.5)*k;v['R'][1]+=.018*sin(a-.7)*k
        if STAR==3:v['spin']=v['spin']+np.array([7*sin(a),1.5*sin(a+1),0]);v['star']=v['star']+np.array([0,.022*sin(a-.9),0]);v['drift']=v['drift']+np.array([26*sin(a-.4),.05*sin(a+.8),0])
    return f
T_=(1,{})
C['idle']=(({1:3.8,2:4.0,3:5.2}[STAR]),[(0,{}),(.28,up(head=(0,-12,-7),turn=(0,-6,0),hips=(-.018,-.02,0),L=(.40,-.80,.34) if STAR==1 else (.60,-.50,.50))),(.62,up(head=(2,14,8),turn=(0,5,0),hips=(.018,-.02,0),R=(.38,-.80,.36) if STAR==1 else (.60,-.50,.50))),(1,{})],float_(1.2,2 if STAR<3 else 1),True)
def step(t,st,duty,lift):
    if t<duty:k=t/duty;return st*(.5-k),0.,-8*max(0,1-k/.2)+26*max(0,(k-.62)/.38)**1.5
    k=(t-duty)/(1-duty);return st*(-.5+k*k*(3-2*k)),lift*sin(np.pi*k)**1.1,26*(1-k)**1.5-8*max(0,(k-.55)/.45)
def walk(u,v):      # on the balls of his feet, turning his palms over at each step
    c=cos(TAU*u)
    for q,ph in (('fL',0.),('fR',.5)):z,y,h=step((u+ph)%1,.54,.56,.11);v[q]=np.array([.11,z+.01,y,10,h+4])
    w=cos(TAU*(u-.29));v['hips']=np.array([.030*w,-.024-.020*cos(2*TAU*(u-.02)),.01]);v['turn']=np.array([4,-11*c,-3*w]);v['spine']=np.array([3,18*c,5*w]);v['head']=np.array([2,0,-6*w])
    v['L']=np.array([.52,-.62+.16*max(0,-c),.24-.42*c]);v['R']=np.array([.52,-.62+.16*max(0,c),.24+.42*c]);v['La']=np.array([-.5,.2-.4*c,.6]);v['Ra']=np.array([-.5,.2+.4*c,.6])
    if STAR==3:v['spin']=v['spin']+np.array([9*sin(TAU*u),-3,0]);v['star']=np.array([0,.02*cos(2*TAU*u),-.02]);v['drift']=np.array([20*sin(TAU*u),.05*cos(TAU*u),0])
C['walk']=({1:.86,2:.92,3:1.06}[STAR],[(0,{})],walk,True)
LF=dict(fL=(W-.02,.26,0,10,0),fR=(W,-.14,0,34,26));RF=dict(fR=(W-.02,.26,0,10,0),fL=(W,-.14,0,34,26));mid=dict(fL=(W,.12,.02,14,0),fR=(W,-.05,0,26,6));op=dict(Rg=(0,),Lg=(0,));wh=lambda a,**k:dict(spin=(a,4,0),**k) if STAR==3 else k
def rest(g=None):
    def f(u,v):
        e=1-bell(u,0,.12,.88,1);float_(e*.9)(u,v)
        if g:g(u,v)
    return f
# a handful of paint thrown underarm, right across his body
C['attack']=(1.05,[(0,{}),(.27,up(hips=(-.02,-.06,-.05),turn=(0,-34,0),spine=(4,-26,-4),head=(2,2,-6),R=(.62,-.62,-.42),Ra=(0,-.4,-1),L=(.10,-.20,.80),La=(-.7,.5,.4),**wh(-20))),(.43,up(hips=(.02,-.05,.09),turn=(2,16,0),spine=(6,24,3),head=(0,-2,6),R=(.02,.18,.96),Ra=(-.2,.5,1),L=(.70,-.45,-.20),**op,**LF,**wh(30))),(.55,up(hips=(.02,-.045,.085),turn=(2,20,0),spine=(4,28,3),R=(-.14,.38,.84),Ra=(-.4,.8,.6),L=(.72,-.42,-.24),**op,**LF,**wh(38))),(.80,mid),T_],rest(),False)
# backhand off a full quarter turn, the robe swinging out behind
C['attack2']=(1.05,[(0,{}),(.27,up(hips=(.02,-.07,-.03),turn=(0,40,0),spine=(8,34,5),head=(3,-6,8),R=(-.40,-.10,.62),Ra=(-1,.2,-.2),L=(.60,-.55,-.35),**wh(24))),(.43,up(hips=(-.02,-.02,.08),turn=(-2,-20,0),spine=(-2,-26,-4),head=(-3,4,-8),R=(.62,.16,.74),Ra=(.6,.3,1),L=(.20,-.55,.55),**op,**RF,**wh(-34))),(.55,up(hips=(-.02,-.02,.07),turn=(-2,-30,0),spine=(-3,-34,-4),R=(.90,.22,.30),Ra=(1,.3,.3),L=(.16,-.55,.58),**op,**RF,**wh(-42))),(.82,up(fR=(W,.10,.02,16,0),fL=(W,-.02,0,16,4))),T_],rest(),False)
# both palms pushed out from the chest off a stamp
C['attack3']=(1.08,[(0,{}),(.28,up(hips=(0,-.02,-.07),turn=(-6,0,0),spine=(-14,0,0),head=(-6,0,0),R=(.16,-.18,.30),L=(.16,-.18,.30),Ra=(-.2,1,-.1),La=(-.2,1,-.1),Rp=(1,-.3,-.4),Lp=(1,-.3,-.4),fL=(W-.02,.16,.16,10,-8),**wh(-14))),(.43,up(hips=(0,-.10,.12),turn=(6,0,0),spine=(14,0,0),head=(6,0,0),R=(.04,-.02,.98),L=(.04,-.02,.98),Ra=(-.2,1,.1),La=(-.2,1,.1),Rp=(1,-.3,0),Lp=(1,-.3,0),**op,**LF,**wh(22))),(.56,up(hips=(0,-.09,.11),turn=(6,0,0),spine=(12,0,0),R=(.12,.02,.94),L=(.12,.02,.94),Ra=(-.2,1,.0),La=(-.2,1,.0),**op,**LF,**wh(30))),(.82,mid),T_],rest(),False)
# he bows nearly to the floor, dips both hands, and flings them up
C['attack4']=(1.18,[(0,{}),(.32,up(hips=(0,-.17,-.02),turn=(16,0,0),spine=(46,0,0),head=(38,0,0),R=(.26,-.90,.42),L=(.26,-.90,.42),fL=(W+.03,.10,0,22,0),fR=(W+.03,-.06,0,30,8),**wh(-16))),(.38,up(spine=(48,0,0))),(.50,up(hips=(0,.015,.06),turn=(-4,0,0),spine=(-12,0,0),head=(-14,0,0),R=(.30,.62,.66),L=(.30,.62,.66),Ra=(0,.7,1),La=(0,.7,1),fL=(W,.14,.0,16,18),fR=(W,-.04,0,26,26),**op,**wh(40))),(.62,up(hips=(0,.01,.05),turn=(-4,0,0),spine=(-14,0,0),head=(-16,0,0),R=(.46,.80,.34),L=(.46,.80,.34),Ra=(.2,1,.3),La=(.2,1,.3),fL=(W,.14,.0,16,14),fR=(W,-.04,0,26,20),**op,**wh(48))),(.84,mid),T_],rest(),False)
# Star on the Wall: he turns once right round with his arms out, plants himself, and draws eight strokes in the air as one
def whirl(u,v):
    a=360*sm(u,.12,.40);v['turn'][1]+=a;v['spine'][1]*=1;v['head'][1]+=360*sm(u,.17,.43)
    r=np.radians(a)
    for q,m in (('fL',1),('fR',-1)):      # his feet go round under him, one after the other
        b=np.radians(360*sm(u,.12+(.03 if m>0 else 0),.37+(.03 if m>0 else 0)));f=v[q];x,z=f[0]*m,f[1];k=bell(u,.12,.16,.36,.42);v[q]=np.array([(x*cos(b)+z*sin(b))*m,-x*sin(b)+z*cos(b),f[2]+.05*k*max(0,sin(TAU*(u-.12)/.14+(0 if m>0 else np.pi))),f[3]+np.degrees(b)*m,f[4]+16*k])
    if STAR==3:v['spin'][0]+=360*sm(u,.10,.62);v['drift'][0]+=360*sm(u,.14,.78);v['drift'][1]+=.30*bell(u,.2,.42,.6,.95)
arm=dict(R=(.92,.12,.12),L=(.92,.12,.12),Ra=(.4,.8,.2),La=(.4,.8,.2),Rp=(.2,-1,-.4),Lp=(.2,-1,-.4))
C['cast']=(1.85,[(0,{}),(.12,up(hips=(0,-.08,0),spine=(12,-14,0),head=(8,0,0),R=(.10,-.40,.55),L=(.60,-.50,.10))),(.26,up(hips=(0,.0,0),spine=(-3,0,0),head=(-4,0,0),fL=(.13,.02,0,12,8),fR=(.13,-.02,0,12,8),**arm)),(.41,up(hips=(0,-.06,.02),spine=(2,0,0),head=(0,0,0),fL=(W+.05,.05,0,24,0),fR=(W+.05,-.03,0,26,0),R=(.30,.86,.20),L=(.30,.86,.20),Ra=(-.3,1,0),La=(-.3,1,0),Rp=(1,0,-.2),Lp=(1,0,-.2),**op)),(.52,up(hips=(0,-.10,.03),spine=(6,0,0),head=(0,0,0),R=(.80,-.10,.50),L=(.80,-.10,.50),Ra=(-.2,1,.2),La=(-.2,1,.2),fL=(W+.05,.05,0,24,0),fR=(W+.05,-.03,0,26,0),**op)),(.74,up(hips=(0,-.08,.03),spine=(2,0,0),head=(-6,0,0),R=(.70,.02,.62),L=(.70,.02,.62),Ra=(-.2,1,.2),La=(-.2,1,.2),fL=(W+.05,.05,0,24,0),fR=(W+.05,-.03,0,26,0),**op)),(.88,up(fL=(W+.02,.05,.02,18,0),fR=(W+.02,-.03,0,24,0))),T_],whirl,False)
C['hit']=(.46,[(0,{}),(.26,up(hips=(0,-.04,-.08),turn=(-4,-18,-4),spine=(-16,-14,-8),head=(-14,-12,-12),L=(.50,-.30,.55),R=(.70,-.45,.05),**wh(-10))),(.55,up(spine=(-5,-7,-3),head=(-3,-4,-3),hips=(0,-.03,-.03))),T_],rest(),False)
C['hit2']=(.50,[(0,{}),(.26,up(hips=(.02,-.08,-.04),turn=(6,14,6),spine=(24,16,10),head=(22,16,14),L=(.20,-.50,.50),R=(.50,-.65,-.10),**wh(12))),(.55,up(spine=(9,5,4),head=(8,6,4),hips=(.01,-.04,-.02))),T_],rest(),False)
sh=dict(fL=(W,.20,0,10,0),fR=(W-.05,-.16,0,40,14))
C['salute']=(2.1,[(0,{}),(.24,up(hips=(0,-.02,0),spine=(-4,0,0),head=(-4,0,0),R=(.80,.30,.20),L=(.80,.30,.20),Ra=(.2,1,.1),La=(.2,1,.1),**op,**sh)),(.48,up(hips=(0,-.13,-.05),turn=(10,0,0),spine=(38,0,0),head=(44,0,0),R=(.62,-.55,-.30),L=(.62,-.55,-.30),Ra=(.4,.2,-1),La=(.4,.2,-1),**op,**sh)),(.66,up(hips=(0,-.13,-.05),turn=(10,0,0),spine=(38,0,0),head=(44,0,0),R=(.64,-.52,-.32),L=(.64,-.52,-.32),Ra=(.4,.2,-1),La=(.4,.2,-1),**op,**sh)),(.86,up(fL=(W,.08,.02,14,0),fR=(W,-.05,0,26,4))),T_],rest(),False)
def turnabout(u,v):v['turn'][1]+=8*sin(TAU*3*u)*bell(u,.2,.3,.7,.85);v['hips'][0]+=.03*sin(TAU*3*u)*bell(u,.2,.3,.7,.85)
C['display']=(2.8,[(0,{}),(.20,up(hips=(0,-.06,0),turn=(0,18,0),spine=(2,12,6),head=(2,-20,-8),R=(.30,.80,.20),Ra=(-.4,1,0),L=(.80,-.20,.30),La=(-.2,.3,1),fL=(W+.03,.08,0,22,0),fR=(W+.02,-.06,0,28,10),**op)),(.40,up(hips=(.02,-.04,0),turn=(0,20,0),spine=(-2,14,8),head=(0,-24,-10),R=(.26,.86,.12),Ra=(-.6,1,-.2),L=(.86,-.10,.24),La=(0,.4,1),fL=(W+.03,.08,0,22,0),fR=(W+.02,-.06,0,28,10),**op,**wh(40))),(.62,up(hips=(-.02,-.04,0),turn=(0,-20,0),spine=(-2,-14,-8),head=(0,24,10),L=(.26,.86,.12),La=(-.6,1,-.2),R=(.86,-.10,.24),Ra=(0,.4,1),fL=(W+.03,.08,0,22,8),fR=(W+.02,-.06,0,28,0),**op,**wh(-40))),(.84,up(fL=(W,.06,.02,16,0),fR=(W,-.05,0,22,0))),T_],rest(turnabout),False)
# he covers the mask with both hands, and opens them: it was looking at you all along
C['taunt']=(2.0,[(0,{}),(.22,up(spine=(10,0,0),head=(16,0,0),R=(-.16,.12,.50),L=(-.16,.12,.50),Ra=(-.3,1,-.2),La=(-.3,1,-.2),Rp=(1,-.5,0),Lp=(1,-.5,0),**op)),(.42,up(spine=(14,0,0),head=(22,0,0),R=(-.16,.10,.50),L=(-.16,.10,.50),Ra=(-.3,1,-.2),La=(-.3,1,-.2),Rp=(1,-.5,0),Lp=(1,-.5,0),**op)),(.54,up(hips=(0,-.05,.05),spine=(8,0,0),head=(-4,0,0),R=(.60,.34,.50),L=(.60,.34,.50),Ra=(.2,1,.1),La=(.2,1,.1),**op,**wh(25))),(.78,up(hips=(0,-.05,.05),spine=(8,0,0),head=(-2,0,14),R=(.62,.30,.50),L=(.62,.30,.50),Ra=(.2,1,.1),La=(.2,1,.1),**op,**wh(32))),T_],rest(),False)
C['watch']=(3.2,[(0,{}),(.18,up(head=(4,-46,-16),spine=(2,-12,-3),turn=(0,-12,0))),(.44,up(head=(4,-48,-20),spine=(2,-12,-3),turn=(0,-12,0))),(.58,up(head=(2,44,16),spine=(2,12,3),turn=(0,6,0))),(.82,up(head=(2,46,20),spine=(2,12,3),turn=(0,6,0))),T_],float_(.9,1),False)
# the strings are cut: he folds at the knees, sits, and lies back. The star drops flat behind him
h0=J['hips'][1];fk=dict(fL=(W+.03,.10,0,24,0),fR=(W+.03,-.04,0,30,20))
fl=dict(fL=(W+.05,.50,.05,26,-62),fR=(W+.02,.44,.05,34,-58))      # flat on his back, legs out
stf=lambda y,t,**k:dict(star=(0,y,-.10),spin=(12,t,0),**k) if STAR==3 else k
lie=.17
C['death']=(2.0,[(0,{}),(.10,up(hips=(0,-.03,-.05),spine=(-14,-6,-4),head=(-16,-8,-8),R=(.60,-.10,.40),L=(.60,-.10,.40))),(.28,up(hips=(0,-.30,-.04),turn=(4,0,2),spine=(18,4,4),head=(26,4,8),R=(.40,-.80,.20),L=(.40,-.80,.20),**fk,**stf(.05,4))),(.44,up(hips=(.02,-.56,-.12),turn=(-14,0,3),spine=(10,6,5),head=(20,6,12),R=(.56,-.72,-.10),L=(.50,-.78,.10),grip=(.8,),**fk,**stf(-.10,20))),(.60,up(hips=(.02,lie-h0,-.26),turn=(-66,0,3),spine=(-8,0,3),head=(-58,0,8),R=(.82,-.30,-.10),L=(.86,-.20,-.05),grip=(.45,),**dict(fL=(W+.04,.26,.03,22,-14),fR=(W+.05,.16,.02,28,-4)),**stf(-.70,74))),(.68,up(hips=(.02,lie-h0+.02,-.28),turn=(-78,0,2),spine=(-6,0,2),head=(-72,0,14),R=(.86,.10,-.06),L=(.90,.05,-.04),grip=(.35,),**fl,**stf(-.84,88))),(1,up(hips=(.02,lie-h0,-.28),turn=(-82,0,2),spine=(-6,0,2),head=(-78,0,22),R=(.88,.12,-.10),L=(.92,.05,-.10),grip=(.3,),**fl,**stf(-.84,88)))],(lambda u,v:v.__setitem__('drift',np.array([70*sm(u,.0,.8),-.5*sm(u,.3,.8),0]))) if STAR==3 else None,False)
only=sys.argv[2].split(',') if len(sys.argv)>2 else None
from concurrent.futures import ProcessPoolExecutor
def _one(n):T,k,e,l=C[n];return n,M.clip(T,k,e,l)
import multiprocessing as mp
with ProcessPoolExecutor(4,mp_context=mp.get_context('fork')) as ex:write(tag,C,dict(ex.map(_one,only or list(C))),M.J,slide=['star',*FL] if STAR==3 else ())
