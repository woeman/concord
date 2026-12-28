# How Illuyanka moves: the coil slides along its own line, the neck draws back and is thrown. python illuyanka_moves.py STAR [clip,clip]
import sys,os,json,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from serpent import *
import importlib.util
STAR=int(sys.argv[1]);tag=f'il{STAR}';I=json.load(open(tag+'.json'));Bn=json.load(open(tag+'-bones.json'));K=pickle.load(open(tag+'-line.pkl','rb'))
class P_:pass
P=P_();P.B=Bn['order'];P.UP=Bn['up'];P.J={k:np.array(v) for k,v in I['joints'].items()};J=P.J
# the coil's line is the maker's own, so the two never disagree
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'illuyanka.py')).read();ns=dict(np=np,smooth=smooth,curve=curve,n_=n_,STAR=STAR);exec(src[src.index('SHAPE={'):src.index('C,hip=line()')],ns)
S=Serpent(K['C'],K['hip'],9,{1:12,2:18,3:24}[STAR])
def line(v):return ns['line'](v)[0]
chains=[dict(bones=['tongue_1','tongue_2','tongue_3'],tip=J['tongue_3']+(J['tongue_3']-J['tongue_2']),k=[420,300,200],c=10,g=1.5,lim=[14,22,30])]
if STAR==2:chains+=[dict(bones=[f'rope{k}_{i}' for i in (1,2,3,4)],tip=J[f'rope{k}_4']+[0,-.085,0],k=[70,50,40,30],c=5,g=9,lim=[60,60,60,60],r=.035,hit=[('hips','neck_1',.20),('neck_1','neck_2',.21),('neck_2','neck_3',.21),('neck_3','neck_4',.21)]) for k in (1,2)]
OPEN={1:0,2:0,3:30}[STAR]      # at three stars he never quite closes his mouth
Mv=Slither(P,S,line,None,chains,dict(head=(4,0,0) if STAR<3 else (-10,0,0),jaw=(OPEN,)))
sn=np.sin;tau=2*np.pi
def breathe(n=1,a=1.):
    def f(u,v):w=sn(tau*u*n);v['loose']=v['loose']+.16*a*w;v['n1']=v['n1']+[1.4*a*w,0,0];v['n2']=v['n2']+[-1.6*a*w,2.*a*sn(tau*u*n+1.),0];v['jaw']=v['jaw']+(1.2 if STAR<3 else 3.)*a*(1+w);v['tail']=np.array([v['tail'][0]+.8*a,tau*u*n])
    return f
def idle(u,v):      # he weaves, slowly, and his head stays where it looks
    breathe(2)(u,v);w=sn(tau*u);z=sn(tau*u-.8);v['n1']=v['n1']+[0,0,4*w];v['n2']=v['n2']+[0,5*w,5*z];v['n3']=v['n3']+[0,4*z,-5*w];v['turn']=v['turn']+1.6*w;v['wave']=np.array([.012,tau*u])
def walk(u,v):      # the front reaches, the coil flows up after it: twice a stride, once to each side
    w=sn(tau*u);z=np.cos(tau*u);b=sn(2*tau*u);v['slide']=np.array([.10*(b+.0)]);v['n1']=v['n1']+[15+7*b,0,9*w];v['n2']=v['n2']+[17+5*sn(2*tau*u-.6),9*z,10*w];v['n3']=v['n3']+[8+5*sn(2*tau*u-1.2),9*z,-8*w];v['head']=v['head']+[4*sn(2*tau*u-1.6),5*z,-3*w];v['turn']=np.array([7*w]);v['lean']=np.array([.045*w,.05+.03*b]);v['wave']=np.array([.055,tau*u*2]);v['loose']=np.array([.5-.8*b]);v['tail']=np.array([1.6,tau*u*2]);v['flat']=np.array([.5+.4*b]);v['hips']=np.array([.02*w,.0,.03*b])
C={}
O=lambda j:max(j,OPEN*.7)
C['idle']=(5.4,[(0,{}),(1,{})],idle,True)
C['walk']=(1.15,[(0,{}),(1,{})],walk,True)
# the strike: drawn back into the S, held, thrown straight, and pulled home
def bite(side,deep=1.):
    s=side;return [(0,{}),(.24,dict(n1=(-9,0,3*s),n2=(-17,10*s,8*s),n3=(-24,16*s,4*s),head=(6,10*s,6*s),jaw=(O(8),),slide=(-.10,),lean=(-.02*s,-.07),loose=(-.6,))),(.33,dict(n1=(-10,0,3*s),n2=(-19,10*s,8*s),n3=(-26,16*s,4*s),head=(-8,8*s,6*s),jaw=(34,),slide=(-.11,),lean=(-.02*s,-.08),loose=(-.7,))),
      (.44,dict(n1=(38*deep,-4*s,-4*s),n2=(62*deep,-6*s,-5*s),n3=(66*deep,-4*s,0),head=(10,-4*s,-6*s),jaw=(46,),slide=(.20,),lean=(.02*s,.12),loose=(.7,))),(.50,dict(n1=(40*deep,-4*s,-4*s),n2=(66*deep,-8*s,-5*s),n3=(70*deep,-6*s,0),head=(20,-8*s,-10*s),jaw=(4,),slide=(.21,),lean=(.02*s,.13))),(.62,dict(n1=(27*deep,0,0),n2=(42*deep,-4*s,0),n3=(42*deep,-4*s,0),head=(14,-6*s,-4*s),jaw=(O(4),),slide=(.12,),lean=(0,.07))),(1,{})]
C['attack']=(1.1,bite(1),None,False)
C['attack2']=(1.1,bite(-1),None,False)
C['attack3']=(1.15,[(0,{}),(.22,dict(n1=(-4,14,10),n2=(-10,34,16),n3=(-10,46,10),head=(4,52,8),jaw=(O(4),),turn=(14,),lean=(.05,-.03))),(.30,dict(n1=(-4,16,10),n2=(-10,38,17),n3=(-10,50,10),head=(4,58,8),turn=(16,),lean=(.05,-.03))),(.44,dict(n1=(24,-10,-12),n2=(42,-22,-16),n3=(44,-34,-8),head=(16,-20,-14),jaw=(O(16),),turn=(-14,),lean=(-.05,.09),slide=(.12,))),(.54,dict(n1=(20,-16,-14),n2=(34,-38,-16),n3=(34,-56,-6),head=(14,-46,-12),jaw=(O(10),),turn=(-19,),lean=(-.06,.05),slide=(.12,))),(.72,dict(n1=(6,-6,-5),n2=(8,-14,-5),n3=(6,-20,0),head=(6,-16,-3))),(1,{})],None,False)      # the side of his head, swung like a hammer
C['attack4']=(1.3,[(0,{}),(.26,dict(n1=(-13,0,0),n2=(12,0,0),n3=(8,0,0),head=(-16,0,0),jaw=(O(10),),slide=(.05,),lean=(0,-.04),loose=(-1.,),flat=(-1.,))),(.38,dict(n1=(-15,0,0),n2=(9,0,0),n3=(2,0,0),head=(-24,0,0),jaw=(38,),slide=(.05,),lean=(0,-.05),loose=(-1.1,),flat=(-1.1,))),(.505,dict(n1=(40,0,0),n2=(74,0,0),n3=(88,0,0),head=(46,0,0),jaw=(44,),slide=(.10,),lean=(0,.14),loose=(1.,),flat=(1.5,))),(.55,dict(n1=(41,0,0),n2=(76,0,0),n3=(92,0,0),head=(50,0,0),jaw=(8,),slide=(.10,),lean=(0,.14),loose=(1.,),flat=(1.6,))),(.68,dict(n1=(34,0,0),n2=(58,4,0),n3=(64,6,0),head=(34,6,4),jaw=(O(6),),lean=(0,.09))),(1,{})],None,False)      # he goes up to his full height and falls on them
# Stolen Heart: he looks them in the eye, strikes, and swallows what he took; it goes down his neck to where the heart is
def gulp(u,v):
    a=smooth(np.array(u),.58,.66)*(1-smooth(np.array(u),.86,.96));w=sn((u-.58)*tau*3.2);v['n3']=v['n3']+[5*a*w,0,0];v['n2']=v['n2']+[4*a*sn((u-.62)*tau*3.2),0,0];v['jaw']=v['jaw']+4*a*(1+w)
C['cast']=(1.9,[(0,{}),(.14,dict(n1=(-6,0,0),n2=(-10,0,6),n3=(-14,4,4),head=(6,4,8),jaw=(O(2),),slide=(-.06,),loose=(-.5,))),(.27,dict(n1=(-6,0,0),n2=(-15,0,-6),n3=(-22,-4,-4),head=(0,-4,-8),jaw=(24,),slide=(-.14,),lean=(0,-.09),loose=(-.9,))),(.32,dict(n1=(-7,0,0),n2=(-16,0,-4),n3=(-24,-2,-2),head=(-8,0,-4),jaw=(48,),slide=(-.15,),lean=(0,-.10),loose=(-1.,))),(.395,dict(n1=(42,0,0),n2=(68,0,0),n3=(71,0,0),head=(12,0,0),jaw=(56,),slide=(.24,),lean=(0,.15),loose=(.9,))),(.43,dict(n1=(43,0,0),n2=(71,0,0),n3=(74,0,0),head=(22,0,8),jaw=(10,),slide=(.24,),lean=(0,.15),loose=(.9,))),(.48,dict(n1=(38,4,0),n2=(62,10,0),n3=(64,14,0),head=(16,20,16),jaw=(12,),slide=(.18,),lean=(0,.12))),(.58,dict(n1=(-10,0,0),n2=(8,0,0),n3=(2,0,0),head=(-46,0,0),jaw=(30,),slide=(.03,),lean=(0,-.03))),(.76,dict(n1=(-12,0,0),n2=(8,0,0),n3=(2,0,0),head=(-34,0,0),jaw=(O(8),),slide=(.03,),loose=(1.,),flat=(-.6,))),(.88,dict(n1=(-2,0,0),n2=(-4,0,0),n3=(-6,0,0),head=(2,0,0),jaw=(O(10),),loose=(.6,))),(1,{})],gulp,False)
C['hit']=(.5,[(0,{}),(.22,dict(n1=(-9,-6,5),n2=(-15,-16,10),n3=(-14,-24,8),head=(-12,-24,12),jaw=(28,),slide=(-.05,),lean=(.03,-.06))),(.55,dict(n1=(-2,-2,2),n2=(-5,-6,4),n3=(-6,-8,3),head=(0,-8,4),jaw=(O(10),))),(1,{})],None,False)
C['hit2']=(.55,[(0,{}),(.26,dict(n1=(10,6,-6),n2=(24,12,-12),n3=(30,16,-10),head=(30,18,-14),jaw=(O(6),),slide=(-.04,),lean=(-.03,.02),flat=(.8,))),(.55,dict(n1=(4,2,-2),n2=(9,5,-4),n3=(11,6,-3),head=(12,6,-4))),(1,{})],None,False)
C['salute']=(2.4,[(0,{}),(.30,dict(n1=(16,0,0),n2=(34,0,0),n3=(46,0,0),head=(44,0,0),jaw=(0,),flat=(.8,))),(.60,dict(n1=(17,0,0),n2=(35,0,0),n3=(47,0,0),head=(46,0,0),jaw=(0,),flat=(.8,))),(.84,dict(n1=(-3,0,0),n2=(-5,0,0),n3=(-5,0,0),head=(-4,0,0))),(1,{})],None,False)
def roar(u,v):a=smooth(np.array(u),.24,.34)*(1-smooth(np.array(u),.72,.84));v['head']=v['head']+[1.6*a*sn(u*84),1.4*a*sn(u*67),0];v['jaw']=v['jaw']+2.*a*sn(u*93);v['n3']=v['n3']+[1.5*a*sn(u*71),0,0]
C['display']=(2.9,[(0,{}),(.16,dict(n1=(8,0,0),n2=(16,0,0),n3=(18,0,0),head=(20,0,0),jaw=(O(0),),flat=(1.,),slide=(-.06,))),(.34,dict(n1=(-13,0,0),n2=(12,0,0),n3=(4,0,0),head=(-38,-6,0),jaw=(50,),flat=(-1.2,),slide=(.04,),loose=(-.8,))),(.52,dict(n1=(-13,0,4),n2=(12,8,4),n3=(4,8,0),head=(-36,12,0),jaw=(52,),flat=(-1.2,),slide=(.04,),loose=(-.8,))),(.70,dict(n1=(-12,0,-4),n2=(11,-8,-4),n3=(4,-6,0),head=(-34,-10,0),jaw=(46,),flat=(-1.1,),slide=(.04,),loose=(-.7,))),(.86,dict(n1=(3,0,0),n2=(6,0,0),n3=(6,0,0),head=(8,0,0),jaw=(O(6),))),(1,{})],roar,False)
C['taunt']=(2.0,[(0,{}),(.20,dict(n1=(-8,0,0),n2=(-14,0,0),n3=(-18,0,0),head=(-4,0,0),jaw=(O(4),),slide=(-.08,))),(.36,dict(n1=(16,0,0),n2=(24,0,0),n3=(20,0,0),head=(0,-8,0),jaw=(48,),slide=(.12,),lean=(0,.06))),(.68,dict(n1=(16,0,0),n2=(24,0,0),n3=(20,0,0),head=(0,10,0),jaw=(46,),slide=(.12,),lean=(0,.06))),(1,{})],roar,False)
C['watch']=(3.6,[(0,{}),(.20,dict(n1=(0,-8,0),n2=(-2,-24,3),n3=(-2,-38,2),head=(2,-52,3),turn=(-6,))),(.40,dict(n1=(0,-8,0),n2=(-4,-25,3),n3=(-4,-40,2),head=(-2,-54,3),turn=(-6,))),(.62,dict(n1=(0,8,0),n2=(-2,24,-3),n3=(-2,38,-2),head=(2,52,-3),turn=(6,))),(.80,dict(n1=(0,8,0),n2=(-4,25,-3),n3=(-4,40,-2),head=(-2,54,-3),turn=(6,))),(1,{})],breathe(2),False)
# he rears once, the strength goes out of him from the head down, and he falls across his own coils
D={1:(82,104,100),2:(74,112,108),3:(74,114,112)}[STAR]
C['death']=(2.0,[(0,{}),(.12,dict(n1=(-12,4,4),n2=(6,10,8),n3=(-2,14,8),head=(-44,16,12),jaw=(46,),slide=(.05,),loose=(-.8,))),(.26,dict(n1=(-9,-4,-4),n2=(8,-10,-10),n3=(0,-16,-10),head=(-30,-20,-14),jaw=(40,),slide=(.06,),loose=(-.8,))),(.46,dict(n1=(26,8,6),n2=(44,16,10),n3=(58,20,10),head=(54,22,18),jaw=(18,),flat=(.8,),loose=(.4,))),(.62,dict(n1=(D[0],18,8),n2=(D[1],30,8),n3=(D[2],36,6),head=(70,38,34),jaw=(22,),flat=(1.8,),loose=(1.4,),slide=(-.05,))),(.69,dict(n1=(D[0]-5,18,8),n2=(D[1]-7,30,8),n3=(D[2]-8,36,6),head=(60,38,38),jaw=(16,),flat=(1.6,),loose=(1.3,),slide=(-.05,))),(1,dict(n1=(D[0]+1,19,8),n2=(D[1]+1,31,8),n3=(D[2],37,6),head=(68,39,42),jaw=(20,),flat=(2.1,),loose=(1.6,),slide=(-.06,)))],None,False)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    from move import write
    def one(n):T,k,e,l=C[n];return n,Mv.clip(T,k,e,l)
    todo=sys.argv[2].split(',') if len(sys.argv)>2 else list(C)
    with ProcessPoolExecutor(4,mp_context=mp.get_context('fork')) as ex:R=dict(ex.map(one,todo))
    for n,c in R.items():      # nothing may go through the floor
        low=min((X[b][1]-(.9 if b!='head' else .16*ns['HS']/ns['NK'])*(ns['NK'] if 'neck' in b or b=='head' else 0),b) for G,X in c['frames'] for b in ['head']+[x for x in P.B if 'neck' in x])
        if low[0]<-.01:print(n,'low',low)
    write(tag,C,R,J)
