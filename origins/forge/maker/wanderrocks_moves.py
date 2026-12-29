# How the Wandering Rocks move: they walk on the two stones as on two feet, heave, and clash together; the olive sways over them, the serpent slides on them as they shift, the eagle rides.
# python wanderrocks_moves.py STAR [clip,clip]
import sys,os,json,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from laid import *
from move import figure,write
STAR=int(sys.argv[1]);I=STAR-1;tag=f'wr{STAR}';P=figure(tag);J=P.J;K=pickle.load(open(tag+'-line.pkl','rb'));SN=Laid('',**{k:K[k] for k in ('base','out','head','look','r','L','n','a','b')});SN.J=J;sn=np.sin;sb=np.r_[0,np.cumsum(np.linalg.norm(np.diff(SN.base,axis=0),axis=1))];bl=sb[-1]
W4=lambda R,X,b:(lambda p:(p-J[b])@R.T+X)
ZV=dict(hd=(0,0,0),look=(0,0,0),jaw=(-5,),wave=(0,0),L=(0,0,0),Lt=(0,0,0),R=(0,0,0),Rt=(0,0,0),tree=(0,0,0),crown=(0,0,0),up=(0,),fire=(0,),lick=(0,),sea=(0,),bird=(0,0,0),btilt=(0,0,0),bh=(0,0,0),wing=(0,),fold=(0,),all=(0,0,0),tip=(0,0,0),drop=(0,))
BY=J['tree_1'][1]
def put(v,G,X):
    v={k:A_(x,float) for k,x in v.items()};ph=float(v['lick'][0]);D={}
    for q in 'LR':      # each stone turns about the middle of its foot
        b='rock_'+q;G[b]=eu(v[q+'t']);X[b]=J[b]+v[q];D[q]=W4(G[b],X[b],b)
    top=(D['L'](J['tree_1'])+D['R'](J['tree_1']))/2;df=D['R'](J['tree_1'])-D['L'](J['tree_1']);roll=np.degrees(np.arctan2((X['rock_R']-X['rock_L'])[1],2*J['rock_R'][0]))*.5;a=(v['Lt']+v['Rt'])*.35
    G['hips']=np.eye(3);X['hips']=J['hips']+(v['L']+v['R'])/2;T1=eu(v['tree']*.5+a+A_([0,0,-roll*.8]));G['tree_1']=T1;X['tree_1']=top+A_([0,float(v['up'][0]),0]);at=lambda n:X[P.UP[n]]+G[P.UP[n]]@(J[n]-J[P.UP[n]])
    G['tree_2']=T1@eu(v['tree']*.5);X['tree_2']=at('tree_2');G['crown']=G['tree_2']@eu(v['crown']);X['crown']=at('crown')
    for i in range(4):b=f'bough_{i+1}';w=ph+i*1.7;s=1+abs(float(v['crown'][0]))*.12;G[b]=G['crown']@eu((1.4*sn(w)*s,1.0*sn(w*1.0+1),1.6*np.cos(w)*s));X[b]=at(b)
    fl=float(v['fire'][0]);i=1
    while f'fire_{i}' in J:b=f'fire_{i}';w=ph*2+i*2.1;G[b]=G['crown']@eu((5*sn(w),0,6*np.cos(w)));X[b]=at(b)+A_([0,(.020*sn(w*1.+.7)+fl),0])*(1. if STAR==1 else J['crown'][1]/1.6);i+=1
    # the serpent: the line it lies on goes with whichever stone is under it, and with the trunk where it is round the trunk
    amp,phs=v['wave'];
    def shape(B0,O):
        x=smooth(B0[:,0],-.22,.22)[:,None];q=D['L'](B0)*(1-x)+D['R'](B0)*x;t=(smooth(B0[:,1],BY-.05,BY+.18)*(1-smooth(np.hypot(B0[:,0],B0[:,2]),.36,.60)))[:,None];z=W4(G['tree_1'],X['tree_1'],'tree_1')(B0);q=q*(1-t)+z*t;en=smooth(sb,0,.4)*(1-smooth(sb,bl-.4,bl));q=q+O*(amp*np.maximum(sn(sb*5.5-phs),-.1)*en)[:,None];d=float(v['drop'][0]);q=q-A_([0,1.,0])*d*smooth(q[:,1:2],.3,1.2);return q,O
    carry_=(X['tree_1']-J['tree_1'])*.8+(X['rock_L']-J['rock_L'])*.2;SN.pose(G,X,v['hd']+carry_,v['look'],shape,float(v['jaw'][0]))
    if 'bird' in J:
        b=('tree_1' if STAR==2 else 'rock_R');G['bird']=G[b]@eu(v['btilt']);X['bird']=W4(G[b],X[b],b)(J['bird'])+v['bird'];G['bhead']=G['bird']@eu(v['bh']);X['bhead']=at('bhead');w=float(v['wing'][0])-(34 if STAR==3 else 0);fo=float(v['fold'][0])
        for q,m in (('L',1),('R',-1)):G['bwing_'+q]=G['bird']@eu((0,0,-w*m));X['bwing_'+q]=at('bwing_'+q);G['btip_'+q]=G['bwing_'+q]@eu((0,0,-(w*.55+fo)*m));X['btip_'+q]=at('btip_'+q)
    T=eu(v['tip'])
    for b in P.B:
        if b in G and b!='root':G[b]=T@G[b];X[b]=T@X[b]+v['all']
    se=float(v['sea'][0]);i=1
    while f'sea_{i}' in J:b=f'sea_{i}';w=ph+i*tau/3;G[b]=eu((1.5*sn(w),0,1.5*np.cos(w)));X[b]=J[b]+[0,.018*sn(w)+se,0];i+=1
Mv=Loose(P,ZV,put);C={};E3=(1.,1.,1.);F=(.62,.90,1.15)[I]
def k_(**q):return {a:(b if isinstance(b,tuple) else (b,)) for a,b in q.items()}
def add(v,**k):
    for q,w in k.items():v[q]=v[q]+np.asarray(w,float)
def life(n=1,a=1.):      # what never stops: leaves, fire, water, a slow slide of the serpent
    def f(u,v):w=tau*u*n;add(v,lick=(w,),crown=(1.1*a*sn(w),0,1.5*a*np.cos(w)),wave=(.004*STAR,w),hd=(.018*F*a*sn(w-.6),.018*F*a*sn(w),.015*F*a*sn(w-1.1)),look=(2*a*sn(w-1),2.5*a*sn(w-1.6),1.5*a*sn(w)),jaw=(1.*sn(w),),btilt=(1.2*a*sn(w),0,0),wing=(2.5*a*sn(w-.5),))
    return f
def idle(u,v):
    life(2)(u,v);w=tau*u;add(v,L=(0,.018*max(0,sn(w)),0),R=(0,.018*max(0,-sn(w)),0),Lt=(0,0,-1.3*max(0,sn(w))),Rt=(0,0,1.3*max(0,-sn(w))),tree=(.6*sn(2*w),0,1.4*sn(w)),hd=(.08*F*sn(w),.03*F*sn(2*w),0),look=(0,15*sn(w-.5),-5*sn(w)));g=lambda a,b:smooth(A_(u),a,a+.04)*(1-smooth(A_(u),b,b+.04));add(v,bh=(4*g(.2,.4),34*g(.14,.42)-30*g(.58,.82),0));s=g(.46,.54);add(v,wing=(10*s,))
def walk(u,v):      # one stone, then the other
    life(1,1.4)(u,v)
    for q,p,m in (('L',0.,-1),('R',.5,1)):
        x=(u-p)%1;st=.30*(.8,1.,1.1)[I]
        if x<.5:k=x/.5;z=st*(.5-k);h=0;t=(0,0,0)
        else:k=(x-.5)/.5;e=k*k*(3-2*k);z=st*(e-.5);h=sn(np.pi*k)**.8*.15*(.8,1.,1.1)[I];t=(-10*sn(tau*k)*.9,0,m*5*sn(np.pi*k))
        add(v,**{q:(0,h,z),q+'t':t})
    w=tau*u;add(v,tree=(3*sn(2*w+.6),0,3*sn(w+.3)),crown=(4*sn(2*w-.3),0,5*sn(w-.4)),hd=(.05*F*sn(w),.05*F*sn(2*w),.10*F),look=(4*sn(2*w-.8),-8*sn(w),4*np.cos(w)),wing=(12+12*sn(2*w),),btilt=(5*sn(2*w),0,4*sn(w)),sea=(-.0,))
C['idle']=(5.2,[(0,{}),(1,{})],idle,True);C['walk']=(1.25,[(0,{}),(1,{})],walk,True)
# strikes: one stone hurled forward and down, then the other; the two clapped together; the serpent; everything at once
def slam(s):
    q,o=('R','L') if s>0 else ('L','R');m=s
    return [(0,{}),(.26,k_(**{q:(.05*m,.30*F**.4,-.12),q+'t':(-20,0,9*m),o:(0,0,0),o+'t':(-2,0,2*m)},tree=(-6,0,-3*m),crown=(-6,0,-5*m),hd=(-.06*m*F,.04*F,-.10*F),look=(-6,10*m,0),wing=26,bird=(0,.03,0))),(.34,k_(**{q:(.05*m,.35*F**.4,-.12),q+'t':(-25,0,10*m),o+'t':(-3,0,2*m)},tree=(-8,0,-3*m),crown=(-8,0,-6*m),hd=(-.06*m*F,.05*F,-.12*F),look=(-8,10*m,0),wing=36,bird=(0,.04,0))),(.45,k_(**{q:(-.02*m,-.0,.34),q+'t':(13,0,-3*m),o:(0,0,.04),o+'t':(3,0,0)},tree=(9,0,3*m),crown=(4,0,2*m),hd=(.03*m*F,-.05*F,.16*F),look=(8,-4*m,0),jaw=20,wing=-10,sea=.03)),(.52,k_(**{q:(-.02*m,.02,.33),q+'t':(10,0,-2*m),o:(0,0,.04),o+'t':(2,0,0)},tree=(7,0,2*m),crown=(10,0,4*m),hd=(.03*m*F,-.06*F,.14*F),look=(10,-4*m,0),jaw=12,wing=6)),(.72,k_(**{q:(0,.07,.14),q+'t':(-3,0,2*m)},tree=(1,0,0),crown=(-4,0,0),wing=8)),(1,{})]
C['attack']=(1.15,slam(1),life(1,.4),False);C['attack2']=(1.15,slam(-1),life(1,.4),False)
C['attack3']=(1.2,[(0,{}),(.24,k_(L=(-.22,.10,0),Lt=(0,0,-13),R=(.22,.10,0),Rt=(0,0,13),up=-.02,crown=(-4,0,0),hd=(0,.08*F,-.06*F),wing=30,look=(-8,0,0))),(.33,k_(L=(-.26,.13,0),Lt=(0,0,-16),R=(.26,.13,0),Rt=(0,0,16),up=-.03,crown=(-6,0,0),hd=(0,.10*F,-.08*F),wing=40,look=(-12,0,0),jaw=10)),(.43,k_(L=(.05,.02,.10),Lt=(5,0,5),R=(-.05,.02,.10),Rt=(5,0,-5),up=.10,fire=.10,crown=(5,0,0),hd=(0,.05*F,.14*F),look=(12,0,0),jaw=34,wing=-14,sea=.05)),(.52,k_(L=(.03,0,.08),Lt=(3,0,3),R=(-.03,0,.08),Rt=(3,0,-3),up=.05,fire=.05,crown=(9,0,0),hd=(0,.0,.10*F),look=(10,0,0),jaw=12,wing=10)),(.74,k_(crown=(-3,0,0),wing=6)),(1,{})],life(1,.4),False)
hx=A_(SN.head);tg=lambda a,b,c:tuple((A_([a,b,c])-hx))
BX=tg(*((.22,.62,1.02),(.12,1.05,1.42),(.02,1.10,1.75))[I]);LB=(16,-SN.look[1]*.9,0)
C['attack4']=(1.1,[(0,{}),(.24,k_(hd=(.02*F,.10*F,-.18*F),look=(-10,-8,6),jaw=18,Lt=(-3,0,0),Rt=(-3,0,0),crown=(-3,0,0),btilt=(-4,0,0),wing=14)),(.33,k_(hd=(.02*F,.12*F,-.22*F),look=(-15,-10,8),jaw=46,Lt=(-4,0,0),Rt=(-4,0,0),crown=(-5,0,0),wing=22)),(.45,k_(hd=BX,look=LB,jaw=52,Lt=(4,0,0),Rt=(4,0,0),L=(0,0,.06),R=(0,0,.06),crown=(5,0,0))),(.50,k_(hd=tuple(A_(BX)*1.03),look=(LB[0]+8,LB[1],-6),jaw=-5,Lt=(4,0,0),Rt=(4,0,0),L=(0,0,.06),R=(0,0,.06),crown=(6,0,0))),(.66,k_(hd=tuple(A_(BX)*.5+A_([0,.05*F,0])),look=(8,LB[1]*.5,0),jaw=6)),(1,{})],life(1,.3),False)
# Safe Ground: the stones rise, stand together and come to rest; the fire in the tree goes up
def rumble(u,v):life(2,.7)(u,v);a=float(smooth(A_(u),.10,.22)*(1-smooth(A_(u),.46,.52)));add(v,L=(.006*sn(u*170)*a,.008*sn(u*150)*a,0),R=(.006*sn(u*160)*a,.008*sn(u*181)*a,0),tree=(.8*sn(u*120)*a,0,.9*sn(u*101)*a))
C['cast']=(1.9,[(0,{}),(.16,k_(L=(-.08,-.02,0),Lt=(0,0,-5),R=(.08,-.02,0),Rt=(0,0,5),up=-.04,crown=(4,0,0),hd=(0,-.08*F,.05*F),look=(12,0,0),fold=-6)),(.40,k_(L=(.03,.26,0),Lt=(0,0,3),R=(-.03,.26,0),Rt=(0,0,-3),up=.06,fire=.16,crown=(-6,0,0),hd=(-.02*F,.24*F,.02*F),look=(-14,-8,0),jaw=34,wing=44)),(.49,k_(L=(.03,.29,0),Lt=(0,0,3),R=(-.03,.29,0),Rt=(0,0,-3),up=.07,fire=.20,crown=(-7,0,0),hd=(-.02*F,.27*F,.02*F),look=(-17,-8,0),jaw=40,wing=52)),(.57,k_(L=(.03,0,0),Lt=(1,0,2),R=(-.03,0,0),Rt=(1,0,-2),up=-.02,fire=.06,crown=(7,0,0),hd=(0,.05*F,.05*F),look=(6,-4,0),jaw=22,wing=-8,sea=.05)),(.70,k_(L=(.03,.0,0),R=(-.03,.0,0),up=.0,fire=.12,crown=(-3,0,0),hd=(0,.10*F,0),look=(-4,-4,0),jaw=4,wing=16)),(1,{})],rumble,False)
C['hit']=(.5,[(0,{}),(.24,k_(L=(-.03,.04,-.10),Lt=(-7,0,-4),R=(.02,0,-.05),Rt=(-4,0,0),tree=(-6,0,4),crown=(-9,0,6),hd=(-.05*F,.03*F,-.14*F),look=(-14,-14,10),jaw=24,wing=30,btilt=(-8,0,0))),(.58,k_(Lt=(1,0,0),crown=(5,0,-3),hd=(0,0,-.03*F),jaw=6,wing=8)),(1,{})],life(1,.2),False)
C['hit2']=(.55,[(0,{}),(.27,k_(R=(.04,.05,-.08),Rt=(-6,0,6),L=(-.02,0,-.04),Lt=(-3,0,0),tree=(-4,0,-6),crown=(-6,0,-9),hd=(.07*F,-.06*F,-.08*F),look=(12,14,-12),jaw=10,wing=24,btilt=(6,0,-6))),(.58,k_(Rt=(1,0,0),crown=(4,0,4),jaw=2,wing=6)),(1,{})],life(1,.2),False)
C['salute']=(2.4,[(0,{}),(.32,k_(L=(0,0,-.04),Lt=(9,0,0),R=(0,0,-.04),Rt=(9,0,0),tree=(7,0,0),crown=(8,0,0),hd=(0,-.16*F,.14*F),look=(28,-10,0),btilt=(14,0,0),bh=(18,0,0),wing=12)),(.62,k_(L=(0,0,-.04),Lt=(9,0,0),R=(0,0,-.04),Rt=(9,0,0),tree=(7,0,0),crown=(9,0,0),hd=(0,-.17*F,.14*F),look=(30,-10,0),btilt=(14,0,0),bh=(20,0,0),wing=12)),(1,{})],life(2,.5),False)
def boast(u,v):life(3,.7)(u,v);a=float(smooth(A_(u),.22,.34)*(1-smooth(A_(u),.70,.84)));add(v,look=(1.6*a*sn(u*84),3*a*sn(u*52),0),jaw=(2.5*a*sn(u*93),),wing=(16*a*sn(u*tau*7),),crown=(1.5*a*sn(u*70),0,1.5*a*sn(u*61)))
C['display']=(2.9,[(0,{}),(.16,k_(L=(0,-.02,0),Lt=(3,0,3),R=(0,-.02,0),Rt=(3,0,-3),up=-.03,hd=(0,-.10*F,0),look=(14,0,0))),(.34,k_(L=(-.12,.05,0),Lt=(-3,0,-9),R=(.12,.05,0),Rt=(-3,0,9),up=.02,fire=.12,crown=(-5,0,0),hd=(0,.22*F,.04*F),look=(-20,-10,0),jaw=48,wing=40)),(.70,k_(L=(-.12,.05,0),Lt=(-3,0,-9),R=(.12,.05,0),Rt=(-3,0,9),up=.02,fire=.12,crown=(-5,0,0),hd=(-.06*F,.22*F,.04*F),look=(-16,10,-6),jaw=44,wing=40)),(.84,k_(L=(.03,0,0),Lt=(0,0,2),R=(-.03,0,0),Rt=(0,0,-2),up=.02,crown=(6,0,0),jaw=6)),(1,{})],boast,False)
C['taunt']=(2.0,[(0,{}),(.18,k_(R=(0,.16,.04),Rt=(-10,0,4),crown=(0,0,-4),hd=(0,.06*F,-.10*F),look=(-6,0,0))),(.27,k_(R=(0,0,.06),Rt=(2,0,0),crown=(2,0,3),hd=(0,-.04*F,.24*F),look=(4,-14,10),jaw=46,wing=24)),(.46,k_(L=(0,.16,.04),Lt=(-10,0,-4),crown=(0,0,4),hd=(0,.02*F,.20*F),look=(2,0,0),jaw=26)),(.56,k_(L=(0,0,.06),Lt=(2,0,0),crown=(2,0,-3),hd=(0,-.04*F,.28*F),look=(4,12,-10),jaw=48,wing=30)),(1,{})],life(2,.5),False)
C['watch']=(3.8,[(0,{}),(.20,k_(hd=(-.12*F,.08*F,.0),look=(0,-34,6),bh=(0,40,0),tree=(0,0,2))),(.42,k_(hd=(-.12*F,.11*F,0),look=(-4,-38,-4),bh=(-4,46,0),tree=(0,0,2))),(.62,k_(hd=(.12*F,.05*F,.04*F),look=(2,30,-6),bh=(0,-44,0),tree=(0,0,-2))),(.82,k_(hd=(.12*F,.09*F,.04*F),look=(-4,34,4),bh=(-4,-50,0),tree=(0,0,-2))),(1,{})],life(2),False)
# the end: the stones part, the fire still burning, the serpent lets go, and they go down as rocks do in the sea
DN=tg(*((.36,.42,.72),(.22,.62,1.02),(-.16,.62,1.12))[I]);sk=(.18,.26,.34)[I]
end=k_(L=(-.20,-sk,.02),Lt=(6,0,-20),R=(.20,-sk*.9,-.02),Rt=(4,0,18),up=-(.12,.16,.18)[I],tree=(-20,0,16),crown=(-14,0,12),fire=-(.03,.05,.08)[I],hd=DN,look=(26,-6,46),jaw=22,bird=(.05,-.05,.1),btilt=(16,0,-20),bh=(36,0,-10),wing=-6,fold=10,sea=-.05)
def fade(u,v):life(1,.4*(1-u))(u,v);a=float(smooth(A_(u),.05,.12)*(1-smooth(A_(u),.40,.55)));add(v,L=(.012*sn(u*140)*a,.010*sn(u*131)*a,0),R=(.012*sn(u*150)*a,.010*sn(u*127)*a,0),crown=(2*sn(u*90)*a,0,2*sn(u*77)*a))
mid=lambda k,**q:{**{a:tuple(A_(b)*k) for a,b in end.items()},**k_(**q)}
C['death']=(2.1,[(0,{}),(.14,k_(L=(-.05,.10,0),Lt=(-4,0,-8),R=(.05,.08,0),Rt=(-4,0,8),fire=.10,hd=(0,.16*F,-.12*F),look=(-26,10,10),jaw=48,wing=40,crown=(-8,0,0))),(.36,mid(.45,look=(4,14,10),jaw=30,wing=20)),(.58,mid(1.02)),(.66,mid(.96)),(.74,end),(1,end)],fade,False)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    if len(sys.argv)<3:print('spare',[round(SN.rope(A_(h)*F)[3][-1]-SN.L,2) for h in ((0,0,0),(.02,.12,-.22))])
    def one(n):T,k,e,l=C[n];return n,Mv.clip(T,k,e,l)
    todo=sys.argv[2].split(',') if len(sys.argv)>2 else list(C)
    with ProcessPoolExecutor(3,mp_context=mp.get_context('fork')) as ex:R=dict(ex.map(one,todo))
    write(tag,C,R,J,slide=[b for b in P.B if b!='root'],up=P.UP)
