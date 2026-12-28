# How the Watcher moves: python watcher_moves.py STAR     (after watcher.py; writes the clips and the frames strip.py draws)
import sys,os,json,pickle,numpy as np;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from move import *
STAR=int(sys.argv[1]);tag=f'w{STAR}';info=json.load(open(tag+'.json'));bn=json.load(open(tag+'-bones.json'));TAU=2*np.pi;sin=np.sin
class Body:pass
P=Body();P.J={k:np.array(v) for k,v in info['joints'].items()};P.UP=bn['up'];P.B=bn['order'];J=P.J
LEGS=[(f'leg_{s}_01',f'leg_{s}_02',.104) for s in 'LR']+[(f'leg_{s}_02',f'leg_{s}_03',.066) for s in 'LR'];BACK=[('hips','spine_02',.135),('spine_02','neck_01',.135)]
ch=[]
for i in range(10):
    a,b=J[f'kilt_{i}_1'],J[f'kilt_{i}_2'];an=i/10*2*np.pi;ch.append({'with':('leg_L_01','leg_R_01',float(np.clip(.5+1.3*np.sin(an),0,1)),.95 if np.cos(an)>-.2 else .60)}|dict(bones=[f'kilt_{i}_1',f'kilt_{i}_2'],tip=b+(b-a)*1.0,k=(150,90),c=11,g=5,r=.004,lim=(34,30),hit=LEGS))
ch.append(dict(bones=['hair_1','hair_2','hair_3'],tip=J['hair_3']+[0,-.12,0],k=(140,90,60),c=9,g=7,r=.03,lim=(42,34,30),hit=BACK));ch.append(dict(bones=['guard_1','guard_2','guard_3'],tip=J['guard_3']+[0,-.17,0],k=(170,110,80),c=10,g=7,r=.045,lim=(16,26,24),hit=BACK))
ch.append(dict(bones=['tassel_1','tassel_2'],tip=J['tassel_2']+[0,-.09,0],k=0,c=2.5,g=9.8))
if STAR>1:
    for i in range(4):ch.append(dict(bones=[f'cloak_{i}_{k}' for k in (1,2,3,4)],tip=J[f'cloak_{i}_4']+[0,-.28,-.02],k=(70,34,24,18),c=4.5,g=11,r=.035,lim=(24,30,30,34),hit=BACK+LEGS))
    ch.append(dict(bones=['crest_1','crest_2','crest_3'],tip=J['crest_3']+[0,-.2,-.03],k=(260,130,70),c=9,g=4,r=.03,lim=(12,38,34),hit=BACK))
two=STAR==2      # the second star has a blade in each hand
S=dict(hips=(.0,-.045,0),turn=(0,-20,0),spine=(5,-6,0),head=(2,0,0),R=(.30,-.42,.42),Ra=(.10,.92,.30),Re=(0,.0,1),Rp=(.9,-.6,-.5),L=(.26,-.52,.40),La=(.20,.50,.80) if two else (-.5,.75,.4),Le=(0,-.2,.6) if two else (0,0,0),Lp=(.9,-.7,-.3),fL=(.13,.17,0,8,0),fR=(.17,-.17,0,38,0))
Mv=Mover(P,ch,S);C={}
def breathe(k=1,n=1):
    def f(u,v):b=sin(TAU*u*n);v['hips'][1]+=.006*b*k;v['spine'][0]-=1.6*b*k;v['R'][1]+=.022*b*k;v['L'][1]+=.020*sin(TAU*u*n-.5)*k;v['head'][0]+=.8*sin(TAU*u*n+.8)*k
    return f
C['idle']=(5.2,[(0,{}),(.18,dict(head=(2,0,0),hips=(0,-.045,0),turn=(0,-20,0))),(.32,dict(head=(3,-24,2),turn=(0,-23,0),hips=(-.018,-.047,-.01))),(.50,dict(head=(3,-22,2),turn=(0,-23,0),hips=(-.018,-.047,-.01),Ra=(.10,.92,.30))),(.60,dict(Ra=(.02,.86,.52))),(.66,dict(head=(1,18,-1),turn=(0,-17,0),hips=(.018,-.045,.008),Ra=(.10,.92,.30))),(.84,dict(head=(1,16,-1),turn=(0,-17,0),hips=(.018,-.045,.008))),(1,{**{k:S[k] for k in('head','turn','hips')}})],breathe(1,2),True)
def walk(u,v):     # a heavy, sure stride: heel first, hips over the standing leg, the axe steady at his shoulder
    st,duty=.60,.58
    for q,ph in (('L',0.),('R',.5)):
        t=(u+ph)%1;w=.10
        if t<duty:k=t/duty;z=st*(.5-k);v['f'+q]=np.array([w,z+.02,0,8,-20*max(0,1-k/.16)+34*max(0,(k-.62)/.38)**1.5])
        else:k=(t-duty)/(1-duty);a=(1-duty)/duty;s=k*k*(3-2*k);z=st*(-.5-k*a+(1+a+0)*s*1.0+ (k*a if False else 0));z=st*(-.5+(-a*k)*(1-k)**2+s*1.0+a*(1-k)*k*k*-1*-1*0);v['f'+q]=np.array([w,z+.02,.10*sin(np.pi*k)**1.2+.012*(1-k),8,34*(1-k)**1.5*1.0-20*max(0,(k-.55)/.45)])
    c=sin(TAU*u);v['hips']=np.array([.020*np.cos(TAU*(u-.29)),-.040-.016*np.cos(2*TAU*(u-.02)),.02]);v['turn']=np.array([3,7*np.cos(TAU*u)*-1-4,3.0*np.cos(TAU*(u-.29))*-1]);v['spine']=np.array([5+1.5*sin(2*TAU*u),12*np.cos(TAU*u)-2,2.*np.cos(TAU*(u-.29))]);v['head']=np.array([1+1*sin(2*TAU*u+1),0,0])
    a=np.cos(TAU*u);v['L']=np.array([.22,-.80,.16-.30*a]);v['La']=np.array([.12,-.30-.0*a,1]) if two else np.array([-.2,.35,1]);v['Lp']=np.array([.5,-.3,-1.]);v['R']=np.array([.26,-.50+.03*sin(2*TAU*u),.34+.10*a]);v['Ra']=np.array([.22,.95,-.05+.10*a])
C['walk']=(1.0,[(0,{})],walk,True)
C['attack']=(1.10,[(0,{}),(.30,dict(hips=(-.01,-.02,-.08),turn=(-4,-38,-2),spine=(-14,-26,-6),R=(.52,.62,-.22),Ra=(.05,.50,-.86),Re=(0,.86,.5),Rp=(1,-.1,-.3),L=(.10,-.15,.62),La=(0,.7,.7),fL=(.13,.20,.05,8,-12),head=(0,0,0))),
 (.36,dict(R=(.50,.66,-.20))),(.44,dict(hips=(.03,-.12,.13),turn=(8,16,0),spine=(26,24,4),R=(.02,-.05,.92),Ra=(-.15,.15,1),Re=(0,-1,.1),Rp=(1,.3,-.4),L=(.42,-.70,-.10),La=(.3,.2,.9),fL=(.14,.34,0,6,0),fR=(.17,-.17,0,38,28),head=(6,0,0))),
 (.52,dict(hips=(.03,-.17,.15),turn=(12,24,0),spine=(34,30,6),R=(-.30,-.62,.66),Ra=(-.55,-.60,.62),Re=(-.3,-.8,-.3),head=(8,0,0))),(.66,dict(hips=(.03,-.165,.14),turn=(12,22,0),spine=(31,28,5),R=(-.28,-.62,.62),Ra=(-.55,-.56,.62),Re=(-.3,-.8,-.3),fL=(.14,.34,0,6,0),fR=(.17,-.17,0,38,26),L=(.42,-.68,-.06))),(.84,dict(fL=(.135,.25,.03,8,0),fR=(.17,-.17,0,38,4))),(1,{})],None,False)
C['attack2']=(1.10,[(0,{}),(.30,dict(hips=(-.03,-.06,-.06),turn=(0,-52,0),spine=(4,-40,-4),R=(.80,-.05,-.28),Ra=(.75,.25,-.70),Re=(.7,0,.7),Rp=(.2,-.5,-1),L=(.0,-.20,.60),La=(-.4,.6,.6),head=(0,-6,0))),
 (.44,dict(hips=(.02,-.10,.10),turn=(4,14,0),spine=(12,22,2),R=(.22,-.22,.90),Ra=(.10,.05,1),Re=(-1,0,.1),Rp=(1,-.2,-.2),L=(.55,-.40,-.05),La=(.5,.3,.7),fL=(.15,.30,0,2,0),fR=(.17,-.17,0,38,24),head=(3,0,0))),
 (.53,dict(hips=(.04,-.11,.10),turn=(4,38,0),spine=(12,44,2),R=(-.62,-.20,.52),Ra=(-.96,.12,-.05),Re=(-.2,0,-1),L=(.60,-.50,-.20),head=(3,8,0))),(.68,dict(hips=(.04,-.10,.09),turn=(4,34,0),spine=(11,38,2),R=(-.60,-.26,.50),Ra=(-.93,.2,.0),Re=(-.2,0,-1),fL=(.15,.30,0,2,0),fR=(.17,-.17,0,38,20),head=(3,6,0))),(.85,dict(R=(-.05,-.36,.52),Ra=(-.35,.8,.45),Re=(-.3,0,.6),fL=(.14,.23,.03,8,0),fR=(.17,-.17,0,38,4))),(1,{})],None,False)
C['attack3']=(.95,[(0,{}),(.28,dict(hips=(-.01,-.06,-.07),turn=(0,-4,0),spine=(4,26,0),L=(.36,-.42,-.24),La=(.05,.10,1) if two else (-.5,.7,.5),Le=(0,-1,0) if two else (0,0,0),Lp=(.4,.1,-1),R=(.22,-.30,.45),fL=(.13,.15,.04,8,-8))),
 (.42,dict(hips=(.0,-.10,.16),turn=(5,-44,0),spine=(12,-30,0),L=(-.02,.02,.99),La=(-.12,.06,1) if two else (-.7,.7,.1),Le=(0,-1,0) if two else (0,0,0),Lp=(.8,-.6,0),R=(.52,-.34,.02),Ra=(.4,.85,-.1),fL=(.13,.36,0,4,0),fR=(.17,-.17,0,38,30),head=(4,0,0))),(.55,dict(hips=(.0,-.10,.15),turn=(5,-42,0),spine=(11,-28,0),L=(-.02,.0,.96),fL=(.13,.36,0,4,0),fR=(.17,-.17,0,38,28),R=(.50,-.34,.04),Ra=(.4,.85,-.1))),(.80,dict(fL=(.13,.25,.03,8,0),fR=(.17,-.17,0,38,3),L=(.24,-.40,.46))),(1,{})],None,False)
C['attack4']=(1.15,[(0,{}),(.32,dict(hips=(.02,-.16,-.02),turn=(6,18,0),spine=(26,34,4),R=(-.42,-.66,.38),Ra=(-.80,-.55,-.10),Re=(.1,-.6,.8),Rp=(1,.1,.2),L=(.45,-.55,.0),La=(.4,.4,.8),head=(4,0,0))),
 (.45,dict(hips=(.0,-.05,.13),turn=(-2,-14,0),spine=(-2,-10,-3),R=(.14,-.02,.96),Ra=(.10,.35,.95),Re=(.5,.85,.0),Rp=(1,-.5,0),L=(.40,-.62,-.10),fL=(.13,.31,0,6,0),fR=(.17,-.17,0,38,26),head=(-2,0,0))),(.55,dict(hips=(-.01,.0,.10),turn=(-6,-34,-3),spine=(-16,-26,-8),R=(.50,.62,.36),Ra=(.45,.80,-.35),Re=(.4,.5,.7),head=(-8,0,0))),(.68,dict(hips=(-.01,-.01,.09),turn=(-5,-32,-3),spine=(-14,-24,-7),R=(.50,.56,.34),Ra=(.42,.84,-.3),Re=(.4,.4,.7),fL=(.13,.31,0,6,0),fR=(.17,-.17,0,38,20),head=(-6,0,0))),(.86,dict(fL=(.13,.23,.03,8,0),fR=(.17,-.17,0,38,3))),(1,{})],None,False)
# Hold the Gate: he raises the axe in both fists, stamps, and brings it round in one low sweep across everything in front of him
C['cast']=(1.75,[(0,{}),(.18,dict(hips=(0,.0,-.03),turn=(-4,-10,0),spine=(-16,-4,0),head=(-12,0,0),R=(.18,.86,.28),Ra=(-.10,1,.0),Re=(0,.1,1),Rp=(1,0,-.2),L=(.30,.80,.25),La=(-.1,1,0),Lp=(1,0,-.2),fR=(.17,-.10,.24,24,10))),(.30,dict(hips=(0,.0,-.02),spine=(-19,-4,0),R=(.18,.90,.22),fR=(.17,-.06,.28,20,10),head=(-14,0,0))),
 (.38,dict(hips=(0,-.17,.04),turn=(6,-46,0),spine=(18,-36,0),head=(6,0,0),R=(.72,-.34,-.30),Ra=(.80,-.05,-.55),Re=(.6,0,.8),Rp=(.3,.2,-1),L=(.10,-.36,.60),La=(-.3,.6,.7),fR=(.26,-.16,0,40,0),fL=(.20,.22,0,8,0))),(.47,dict(hips=(0,-.19,.05),turn=(6,-50,0),spine=(18,-40,0),R=(.76,-.32,-.34),Ra=(.78,-.02,-.6))),
 (.56,dict(hips=(.02,-.21,.12),turn=(8,10,0),spine=(24,18,0),R=(.18,-.42,.86),Ra=(.05,-.12,1),Re=(-1,0,0),Rp=(1,.3,0),L=(.62,-.30,-.05),La=(.6,.4,.6),fL=(.20,.30,0,4,0),fR=(.26,-.16,0,40,16))),(.63,dict(hips=(.05,-.20,.12),turn=(6,48,0),spine=(18,48,0),R=(-.66,-.22,.44),Ra=(-.90,.10,-.30),Re=(-.3,0,-1),L=(.70,-.34,-.24),head=(4,10,0))),
 (.74,dict(hips=(.05,-.19,.11),turn=(6,44,0),spine=(16,44,0),R=(-.64,-.24,.42),fL=(.20,.30,0,4,0),fR=(.26,-.16,0,40,14),head=(4,8,0))),(.88,dict(R=(.0,-.30,.55),Ra=(-.2,.9,.4),Re=(-.2,0,.8),fL=(.16,.23,.03,8,0),fR=(.21,-.165,0,38,2))),(1,{})],None,False)
C['hit']=(.47,[(0,{}),(.28,dict(hips=(0,-.07,-.09),turn=(-6,-30,-4),spine=(-16,-16,-8),head=(-14,-10,-6),R=(.45,-.36,.26),L=(.42,-.30,.30),Ra=(.4,.88,.0))),(.55,dict(hips=(0,-.06,-.06),spine=(-7,-12,-4),head=(-4,-4,-2))),(1,{})],None,False)
C['hit2']=(.53,[(0,{}),(.28,dict(hips=(.02,-.10,-.05),turn=(8,-4,6),spine=(24,14,10),head=(20,12,8),R=(.22,-.55,.34),L=(.10,-.55,.36),Ra=(-.1,.8,.55))),(.55,dict(hips=(.01,-.07,-.03),spine=(13,4,4),head=(8,4,3))),(1,{})],None,False)
C['salute']=(2.0,[(0,{}),(.24,dict(hips=(0,-.005,0),turn=(0,0,0),spine=(-6,0,0),head=(-5,0,0),R=(.18,-.36,.42),Ra=(0,1,0),Re=(0,0,1),L=(-.36,-.24,.42),La=(.1,1,.1) if not two else (.55,.85,0),Lp=(1,-.3,0),fL=(.12,.02,0,10,0),fR=(.12,-.02,0,14,0))),(.42,dict(spine=(16,0,0),head=(20,0,0),hips=(0,-.012,-.03),L=(-.36,-.25,.42))),(.60,dict(spine=(16,0,0),head=(20,0,0),hips=(0,-.012,-.03))),(.78,dict(spine=(-4,0,0),head=(-3,0,0),turn=(0,-2,0),hips=(0,-.01,0),L=(-.34,-.26,.42),R=(.18,-.36,.42),fL=(.12,.02,0,10,0),fR=(.12,-.02,0,14,0))),(1,{})],None,False)
C['display']=(2.7,[(0,{}),(.20,dict(hips=(0,.0,.02),turn=(-2,8,0),spine=(-12,10,-4),head=(-10,0,0),R=(.34,.90,.16),Ra=(.12,1,.05),Re=(0,0,1),Rp=(1,0,-.2),L=(.55,-.62,.12),La=(.5,-.3,.6),Lp=(1,-.3,-.6),fL=(.15,.10,0,12,0),fR=(.17,-.10,0,30,0))),(.42,dict(R=(.36,.93,.12),Ra=(.05,1,.1),Re=(-.7,0,.7),spine=(-14,14,-4),head=(-12,14,0),L=(.60,-.58,.10))),(.62,dict(R=(.36,.92,.12),Ra=(.05,1,.1),Re=(.8,0,.6),spine=(-14,-4,-2),head=(-12,-14,0),L=(.60,-.58,.10),turn=(-2,-4,0),hips=(0,.0,.02),fL=(.15,.10,0,12,0),fR=(.17,-.10,0,30,0))),(.80,dict(R=(.40,-.0,.44),Re=(0,0,1))),(1,{})],breathe(.6,2),False)
C['taunt']=(1.9,[(0,{}),(.16,dict(R=(.02,-.18,.95),Ra=(-.05,.35,1),Re=(0,1,0),turn=(2,-28,0),spine=(4,-10,0),head=(-4,0,0),hips=(0,-.05,.05))),(.32,dict(R=(.02,-.14,.96),Ra=(-.05,.30,1),head=(-6,0,0),spine=(2,-12,0))),(.42,dict(R=(-.20,-.34,.46),Ra=(-.55,.80,.05),Re=(-.2,0,1),spine=(-4,4,0),turn=(0,-14,0),hips=(0,-.04,0))),(.47,dict(R=(-.28,-.36,.36),Ra=(-.55,.80,.05))),(.55,dict(R=(-.12,-.32,.50))),(.60,dict(R=(-.28,-.36,.36),spine=(-6,4,0))),(.70,dict(R=(-.12,-.32,.50),spine=(-10,0,0),head=(-12,0,0),L=(.62,-.40,.20),La=(.6,.5,.5))),(.80,dict(spine=(-12,0,0),head=(-13,0,0),L=(.66,-.36,.16)),),(1,{})],None,False)
C['watch']=(3.1,[(0,{}),(.18,dict(hips=(-.03,-.02,-.02),turn=(0,-26,-1),spine=(2,-16,0),head=(-4,-42,2),R=(.24,-.40,.40),Ra=(.30,.94,.10))),(.36,dict(hips=(-.03,-.02,-.02),turn=(0,-26,-1),spine=(2,-16,0),head=(-3,-44,2))),(.56,dict(hips=(.03,-.02,.0),turn=(0,-8,1),spine=(2,14,0),head=(-4,40,-2),Ra=(.05,.96,.2))),(.76,dict(hips=(.03,-.02,.0),turn=(0,-8,1),spine=(2,14,0),head=(-3,42,-2))),(1,{})],breathe(.8,1),False)
# he goes to one knee on the axe, tries to rise, and falls on his face like a statue pushed from its base
def fall(u,v):pass
C['death']=(1.9,[(0,{}),(.10,dict(hips=(0,-.05,-.10),turn=(-6,-22,-3),spine=(-18,-8,-6),head=(-18,-6,-4),R=(.42,-.40,.20),Ra=(.3,.9,.1),L=(.40,-.20,.35))),
 (.30,dict(hips=(.0,-.40,-.06),turn=(8,-10,0),spine=(20,4,2),head=(18,0,0),R=(.18,-.30,.62),Ra=(.0,-.96,.12),Re=(0,.1,1),L=(.10,-.55,.42),La=(0,.2,1),fL=(.15,.26,0,8,0),fR=(.15,-.30,0,16,62),grip=(1,))),
 (.46,dict(hips=(.0,-.34,-.04),turn=(4,-8,0),spine=(12,2,0),head=(2,0,0),R=(.18,-.26,.60),L=(.12,-.50,.44),fL=(.15,.26,0,8,0),fR=(.15,-.30,0,16,58),grip=(1,))),
 (.56,dict(hips=(.01,-.46,.05),turn=(26,-2,-4),spine=(24,4,-6),head=(30,4,0),R=(.40,-.10,.62),Ra=(.4,-.7,.5),L=(.38,-.05,.62),Lg=(.4,),grip=(.75,))),
 (.72,dict(hips=(.02,-.80,.24),turn=(82,6,-6),spine=(-2,2,-4),head=(78,38,-4),R=(.75,.35,.10),Ra=(.75,.62,-.05),Re=(0,.3,.6),L=(.62,.50,.05),La=(.4,.9,0),Lg=(.15,),grip=(0,))),
 (.78,dict(hips=(.02,-.785,.25),turn=(84,6,-5),spine=(-3,2,-3),head=(80,42,-4),grip=(0,))),(1,dict(hips=(.02,-.805,.25),turn=(85,6,-5),spine=(1,2,-3),head=(86,46,-4),R=(.76,.34,.06),Ra=(.75,.62,-.05),Re=(0,.3,.6),L=(.62,.50,.03),La=(.4,.9,0),Lg=(.1,),grip=(0,)))],fall,False)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    def one(n):T,k,e,l=C[n];return n,Mv.clip(T,k,e,l)
    only=sys.argv[2].split(',') if len(sys.argv)>2 else list(C)
    import multiprocessing as mp
    with ProcessPoolExecutor(4,mp_context=mp.get_context('fork')) as ex:R=dict(ex.map(one,only))
    raw=[];o=0;out=[];fr={}
    def push(a):
        global o
        a=np.asarray(a,'<f4').ravel();raw.append(a);i=o;o+=len(a);return i
    for n,c in R.items():out.append(dict(name=n,n=len(c['t']),t=push(c['t']),tracks=[[b,push(q)] for b,q in c['rot'].items()]+[['hips.move',push(c['move']['hips']-J['root'])]]));fr[n]=[(G,X) for G,X in c['frames']]
    np.concatenate(raw).tofile(tag+'-clips.bin');json.dump(out,open(tag+'-clips.json','w'));pickle.dump(fr,open(tag+'-frames.pkl','wb'));print({n:round(C[n][0],2) for n in R})
