# How a bull of cattle.py moves: all fourteen clips, for one animal. A heavy beast that fights with its head. Used by bull_moves.py and pair_moves.py
from prowl import *
S_=np.sin;tau=2*np.pi;smooth_=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
STAND=dict(head=(2,0,0),FR=(0,.03,0,0),FL=(0,-.05,0,0),HR=(0,-.06,0,0),HL=(0,.04,0,0))
class Bull(Prowler):      # the crescent keeps level while the head swings, and the split ground stays under a hoof that is down
    def solve(s,v):
        G,X=super().solve(v);mz=getattr(s,'muzzle',None)
        for _ in range(14):      # his muzzle may touch the ground, never go through it
            if mz is None or abs(v['head'][2])>45 or (X['head']+G['head']@(mz-s.J['head']))[1]>.035:break
            v={**v,'head':v['head']-[3.5,0,0],'spine':v['spine']-[.5,0,0]};G,X=super().solve(v)
        if 'moon' in s.J:G['moon']=part(G['head'],.35);X['moon']=X['head']+part(G['head'],.55)@(s.J['moon']-s.J['head'])
        for leg,n in (('F','fore'),('H','hind')):
            for S in 'LR':
                b=f'crack_{leg}{S}'
                if b in s.J:up=smooth_(X[f'{n}_{S}_4'][1]-s.J[f'{n}_{S}_4'][1],.012,.05);X[b]=(X[f'{n}_{S}_4']-s.J[f'{n}_{S}_4']+s.J[b])*[1,0,1]+[0,-.30*up,0];G[b]=np.eye(3)
        return G,X
def mover(P,tip,muzzle=None,more=()):      # more: chains of his own, such as ropes or trees
    J=P.J;ch=[*more,dict(bones=[f'tail_{i}' for i in range(1,6)],tip=tip,k=[260,170,110,80,60],c=6,g=1.5,lim=[34,44,54,60,66],hit=[('hind_L_2','hind_L_3',.08),('hind_R_2','hind_R_3',.08)],r=.03)]
    if 'beard_1' in J:ch.append(dict(bones=['beard_1','beard_2','beard_3'],tip=tuple(J['beard_3']+[0,-.12,0]),k=[520,420,340],c=16,g=5,lim=[11,13,15]))
    M=Bull(P,ch,STAND);M.muzzle=None if muzzle is None else np.array(muzzle,float);return M
def breathe(n=1,a=1.):
    def f(u,v):w=S_(tau*u*n);v['hips']=v['hips']+[0,-.007*a*(1+w)*.5,0];v['spine']=v['spine']+[1.0*a*w,0,0];v['jaw']=v['jaw']+1.0*a*(1+w);v['head']=v['head']+[1.2*a*S_(tau*u*n-.7),0,0]
    return f
def sway(n,a):
    b=breathe(1)
    def f(u,v):b(u,v);v['turn']=v['turn']+[0,a*S_(tau*u*n),0];v['spine']=v['spine']+[0,-a*S_(tau*u*n),0];v['tail']=np.array([.0,1.])*S_(tau*u*2)
    return f
def gait(duty=.64,st=.42,order=(('HL',0),('FL',.22),('HR',.5),('FR',.72)),bob=1.):
    def walk(u,v):
        for L,ph in order:
            x=(u-ph)%1;y=np.zeros(4)
            if x<duty:q=x/duty;y[1]=st*(.5-q);y[3]=8*smooth_(q,.78,1)
            else:q=(x-duty)/(1-duty);e=q*q*(3-2*q);y[1]=st*(e-.5);y[2]=(.13 if L[0]=='F' else .09)*np.sin(np.pi*q)**1.2;y[3]=(46 if L[0]=='F' else 22)*np.sin(np.pi*min(1,q*1.1))*(1-q*.8)
            y[0]=-.03;v[L]=y
        v['hips']=np.array([.014*S_(tau*(u+.05)),-.020+bob*.012*np.cos(2*tau*u),0]);v['turn']=np.array([.8*S_(2*tau*u),3*S_(tau*(u-.1)),2.6*S_(tau*(u+.02))]);v['spine']=np.array([1.2*S_(2*tau*u+1.),-5*S_(tau*(u-.1)),-3.6*S_(tau*(u+.02))]);v['head']=np.array([5+3.6*S_(2*tau*u+.6),-1.5*S_(tau*u),1.5*S_(tau*u)])
    return walk
def clips(land=1.):
    C={};C['idle']=(5.2,[(0,{}),(.22,dict(head=(5,-9,0))),(.30,dict(head=(9,-10,2))),(.36,dict(head=(1,-8,0))),(.60,dict(head=(4,9,1),hips=(.010,0,0))),(.80,dict(head=(3,6,0))),(1,{})],sway(2,1.6),True)
    C['walk']=(1.05,[(0,{}),(1,{})],gait(),True)
    # a horn driven in low and torn upwards
    hook=lambda a,b,o:(1.1,[(0,{}),(.20,dict(hips=(0,-.05,-.12),turn=(2,3*a,0),spine=(6,14*a,4*a),head=(30,22*a,16*a),jaw=(2,),**{b:(.04,-.08,.10,30)})),(.34,dict(hips=(0,-.09,.04),turn=(3,2*a,0),spine=(9,10*a,4*a),head=(40,18*a,22*a),jaw=(3,),**{b:(.05,.16,.08,14)})),
        (.44,dict(hips=(0,-.05,.22),turn=(1,-2*a,0),spine=(2,-10*a,-4*a),head=(8,-14*a,-10*a),jaw=(8,),**{b:(.05,.30,0,0),o:(.02,.06,0,0)})),(.54,dict(hips=(0,-.02,.20),turn=(-2,-3*a,0),spine=(-7,-15*a,-6*a),head=(-24,-26*a,-20*a),jaw=(12,),**{b:(.05,.30,0,0),o:(.02,.06,0,0)})),(.74,dict(hips=(0,-.03,.06),spine=(0,-4*a,0),head=(6,-6*a,-3*a),**{b:(.03,.14,.05,16)})),(1,{})],None,False)
    C['attack']=hook(1,'FR','FL');C['attack2']=hook(-1,'FL','FR')
    # the whole weight of him, skull first
    C['attack3']=(1.0,[(0,{}),(.22,dict(hips=(0,-.08,-.20),turn=(3,0,0),spine=(6,0,0),head=(34,0,0),FR=(0,-.06,0,0),FL=(0,-.10,0,0))),(.36,dict(hips=(0,-.05,.02),turn=(-6,0,0),spine=(-2,0,0),head=(38,0,0),FR=(.02,.20,.20,34),FL=(.02,.10,.24,40))),(.47,dict(hips=(0,-.12,.34),turn=(4,0,0),spine=(7,0,0),head=(26,0,0),jaw=(3,),FR=(.03,.34,0,0),FL=(.03,.26,0,0),HR=(0,.06,.0,14),HL=(0,.10,0,12))),(.55,dict(hips=(0,-.10,.27),turn=(3,0,0),spine=(4,0,0),head=(16,0,4),FR=(.03,.34,0,0),FL=(.03,.26,0,0),HR=(0,.06,0,8),HL=(0,.10,0,8))),(.72,dict(hips=(0,-.04,.12),head=(-6,0,0),jaw=(8,),FR=(.02,.20,.05,14),FL=(.02,.16,0,0),HR=(0,.02,0,0),HL=(0,.08,0,0))),(1,{})],None,False)
    # both forefeet up, and down
    C['attack4']=(1.25,[(0,{}),(.18,dict(hips=(0,-.13,-.10),turn=(4,0,0),spine=(7,0,0),head=(20,0,0))),(.38,dict(hips=(0,-.03,-.10),turn=(-34,0,0),spine=(-10,0,0),head=(-10,0,0),jaw=(16,),FR=(.0,.14,.74,64),FL=(.0,.02,.66,70))),(.44,dict(hips=(0,-.02,-.06),turn=(-35,0,0),spine=(-10,0,0),head=(-4,0,0),jaw=(18,),FR=(.0,.22,.78,48),FL=(.0,.12,.72,52))),(.54,dict(hips=(0,-.12,.12),turn=(5,0,0),spine=(10,0,0),head=(28,0,0),jaw=(6,),FR=(.03,.24,0,0),FL=(.03,.18,0,0))),(.66,dict(hips=(0,-.11,.10),turn=(4,0,0),spine=(7,0,0),head=(20,0,0),jaw=(4,),FR=(.03,.24,0,0),FL=(.03,.18,0,0))),(.84,dict(head=(-4,0,0),FR=(0,.10,.05,12),FL=(0,.02,0,0))),(1,{})],None,False)
    C['hit']=(.5,[(0,{}),(.24,dict(hips=(.02,-.05,-.09),turn=(-2,-4,4),spine=(-3,-9,5),head=(-12,-22,12),jaw=(12,))),(.55,dict(hips=(.01,-.03,-.03),spine=(-1,-3,1),head=(4,-6,3),jaw=(4,))),(1,{})],None,False)
    C['hit2']=(.55,[(0,{}),(.28,dict(hips=(-.02,-.09,-.05),turn=(3,4,-4),spine=(7,8,-5),head=(26,14,-8),jaw=(3,))),(.55,dict(hips=(-.01,-.05,-.02),spine=(3,3,-1),head=(12,5,-3))),(1,{})],None,False)
    C['salute']=(2.2,[(0,{}),(.32,dict(hips=(0,-.03,-.10),turn=(12,0,0),spine=(9,0,0),head=(22,0,0),FR=(0,.24,0,0),FL=(-.02,-.14,.0,34))),(.62,dict(hips=(0,-.03,-.10),turn=(12,0,0),spine=(9,0,0),head=(25,0,0),FR=(0,.24,0,0),FL=(-.02,-.14,.0,34))),(.84,dict(head=(-6,0,0),FR=(0,.08,.03,6))),(1,{})],None,False)
    bel=lambda a0,a1,b0,b1:(lambda u,v:(lambda a:(v.__setitem__('head',v['head']+[1.4*a*S_(u*90),1.0*a*S_(u*71),0]),v.__setitem__('jaw',v['jaw']+2.*a*S_(u*97))))(smooth_(u,a0,a1)*(1-smooth_(u,b0,b1))))
    C['display']=(2.8,[(0,{}),(.14,dict(hips=(0,-.13,-.06),turn=(3,0,0),head=(18,0,0))),(.32,dict(hips=(0,-.02,-.12),turn=(-34,0,0),spine=(-9,0,0),head=(-26,0,0),jaw=(20,),FR=(.0,.10,.70,66),FL=(.0,.0,.62,72))),(.42,dict(turn=(-35,3,0),head=(-28,8,0),jaw=(22,),FR=(.0,.16,.76,46),FL=(.0,.02,.62,72))),(.52,dict(hips=(0,-.02,-.12),turn=(-34,-3,0),spine=(-9,0,0),head=(-26,-8,0),jaw=(20,),FR=(.0,.08,.66,68),FL=(.0,.12,.74,48))),(.64,dict(hips=(0,-.12,.05),turn=(4,0,0),spine=(7,0,0),head=(16,0,0),jaw=(4,),FR=(.03,.12,0,0),FL=(.03,.08,0,0))),(.80,dict(head=(-14,0,0),jaw=(16,),FR=(.03,.12,0,0),FL=(.03,.08,0,0))),(.90,dict(head=(-6,0,0),jaw=(6,),FR=(0,.06,.04,10))),(1,{})],bel(.24,.34,.50,.60),False)
    # he paws the ground twice and snorts
    paw=lambda t:[(t,dict(FR=(0,.14,.16,40),head=(20,4,0),hips=(0,-.04,-.05))),(t+.07,dict(FR=(0,.16,.0,10),head=(22,4,0),hips=(0,-.05,-.05))),(t+.16,dict(FR=(0,-.20,.02,46),head=(26,2,0),hips=(0,-.05,-.03)))]
    C['taunt']=(2.0,[(0,{})]+paw(.14)+paw(.40)+[(.66,dict(FR=(0,.06,.08,20),head=(12,0,0))),(.76,dict(head=(-12,0,0),jaw=(18,),hips=(0,-.02,.03),spine=(-2,0,0))),(.88,dict(head=(-8,0,0),jaw=(12,))),(1,{})],bel(.70,.76,.86,.92),False)
    C['watch']=(3.3,[(0,{}),(.20,dict(spine=(0,-10,0),head=(-4,-40,2),hips=(-.01,-.01,0))),(.40,dict(spine=(0,-10,0),head=(-6,-42,2),hips=(-.01,-.01,0))),(.62,dict(spine=(0,10,0),head=(-4,40,-2),hips=(.01,-.01,0))),(.80,dict(spine=(0,10,0),head=(0,40,-2),hips=(.01,-.01,0))),(1,{})],breathe(1),False)
    # his knees go, he tries to stand, and the weight of him takes him over
    C['death']=(2.0,[(0,{}),(.12,dict(hips=(0,-.04,-.08),turn=(-6,4,2),spine=(-6,7,4),head=(-24,10,8),jaw=(20,),FR=(.02,.08,.12,24))),(.30,dict(hips=(0,-.12,.02),turn=(16,2,2),spine=(8,2,4),head=(20,4,6),jaw=(6,),FR=(.02,-.18,.02,66),FL=(.02,-.10,.02,62))),(.44,dict(hips=(0,-.08,-.02),turn=(9,0,0),spine=(3,-2,0),head=(-12,-4,0),jaw=(16,),FR=(.02,.06,.0,14),FL=(.02,-.10,.02,56),grip=(1,))),
        (.58,dict(hips=(-.10,-.34,.0),turn=(6,-6,-34),spine=(6,-4,-10),head=(16,-10,-30),jaw=(10,),FR=(.0,-.04,.02,30),FL=(.10,.08,.05,16),HR=(.0,.0,.02,16),HL=(.05,.06,.03,10),grip=(.55,))),
        (.72,dict(hips=(-.24,-.705,.0),turn=(0,-8,-84),spine=(2,-4,-2),head=(4,-10,-82),jaw=(7,),FR=(-.03,.10,.03,14),FL=(-.06,.20,.02,20),HR=(-.03,.10,.03,8),HL=(-.06,-.02,.03,12),grip=(0,))),(.78,dict(hips=(-.24,-.685,.0),turn=(0,-8,-82),head=(0,-12,-78),grip=(0,))),(1,dict(hips=(-.24,-.715,.0),turn=(0,-8,-85),spine=(2,-4,-2),head=(6,-10,-84),jaw=(6,),FR=(-.03,.12,.03,18),FL=(-.08,.24,.0,24),HR=(-.03,.12,.03,10),HL=(-.08,.02,.02,14),grip=(0,)))],None,False)
    return C
def run(Mv,C,names=None):
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    global _m,_c;_m,_c=Mv,C
    with ProcessPoolExecutor(4,mp_context=mp.get_context('fork')) as ex:return dict(ex.map(_one,names or list(C)))
def _one(n):T,k,e,l=_c[n];return n,_m.clip(T,k,e,l)
