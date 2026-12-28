# How the Re'em moves: python reem_moves.py STAR [clip,clip]. A bull's fight, slower and heavier as he grows; the ropes swing and the trees follow late.
import sys,os,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from cattle_moves import *
STAR=int(sys.argv[1]);tag=f'r{STAR}';I=json.load(open(tag+'.json'));Bn=json.load(open(tag+'-bones.json'))
class P_:pass
P=P_();P.B=Bn['order'];P.UP=Bn['up'];P.J={k:np.array(v) for k,v in I['joints'].items()}
C=clips()
if STAR==3:      # a hill does not hurry
    for n_,by in (('walk',1.22),('idle',1.15)):T,K,e,l=C[n_];C[n_]=(T*by,K,e,l)
# Too Big for the Ark: he lowers his horns and measures the doorway, one side and then the other; then he stamps both forefeet down wide, and lifts his head and roars. The stamp lands at one second
def roar(u,v):a=smooth_(u,.66,.72)*(1-smooth_(u,.84,.93));v['head']=v['head']+[1.5*a*S_(u*88),1.1*a*S_(u*69),0];v['jaw']=v['jaw']+2.2*a*S_(u*95)
wide=dict(FR=(.09,.16,0,0),FL=(.09,.12,0,0),HR=(.05,-.04,0,0),HL=(.05,.02,0,0))
C['cast']=(1.7,[(0,{}),(.13,dict(hips=(0,-.05,-.06),turn=(3,3,0),spine=(5,9,3),head=(20,20,12),jaw=(3,))),(.27,dict(hips=(0,-.05,-.06),turn=(3,-3,0),spine=(5,-9,-3),head=(20,-20,-12),jaw=(3,))),(.36,dict(hips=(0,-.13,-.12),turn=(5,0,0),spine=(8,0,0),head=(24,0,0))),
    (.49,dict(hips=(0,-.02,-.10),turn=(-30,0,0),spine=(-8,0,0),head=(-8,0,0),jaw=(12,),FR=(.04,.20,.74,48),FL=(.04,.12,.68,54))),(.588,dict(hips=(0,-.15,.10),turn=(5,0,0),spine=(9,0,0),head=(26,0,0),jaw=(4,),**wide)),(.66,dict(hips=(0,-.14,.06),turn=(4,0,0),spine=(4,0,0),head=(8,0,0),jaw=(10,),**wide)),
    (.73,dict(hips=(0,-.10,.0),turn=(0,0,0),spine=(-6,0,0),head=(-26,5,0),jaw=(24,),**wide)),(.83,dict(hips=(0,-.09,.0),turn=(0,0,0),spine=(-6,0,0),head=(-27,-5,0),jaw=(23,),**wide)),(.92,dict(hips=(0,-.03,.0),head=(-6,0,0),jaw=(6,),FR=(.04,.08,.05,16),FL=(.05,.04,0,0))),(1,{})],roar,False)
if STAR==3:      # rearing would tip the hill off his back: his forefeet leave the ground, and no more
    for n_ in ('attack4','cast','display'):
        T,K,e,l=C[n_];C[n_]=(T,[(t,{**k,'turn':(k['turn'][0]*.62,*k['turn'][1:]),**{f:(k[f][0],k[f][1],k[f][2]*.70,k[f][3]) for f in ('FR','FL') if f in k}} if k.get('turn',(0,))[0]<-20 else k) for t,k in K],e,l)
    T,K,e,l=C['death'];C['death']=(T,[(t,{**k,'head':(k['head'][0],k['head'][1],k['head'][2]*.45)} if 'head' in k and t>.5 else k) for t,k in K],e,l)
if __name__=='__main__':
    J=P.J;more=[]
    if 'rope_1' in J:more.append(dict(bones=['rope_1','rope_2','rope_3'],tip=tuple(J['rope_3']+[0,-.12,0]),k=[520,420,340],c=16,g=5,lim=[24,28,32]))
    for t_,h,k in (('tree_1',1.0,900),('tree_2',.75,980)):
        if t_ in J:more.append(dict(bones=[t_],tip=tuple(J[t_]+[0,h,0]),k=[k],c=13,g=0,lim=[7]))
    M=mover(P,Bn['tip'],Bn['muzzle'],more)
    write(tag,C,run(M,C,sys.argv[2].split(',') if len(sys.argv)>2 else None),J,slide=[])
