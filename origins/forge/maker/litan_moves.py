# How Litan moves: every head has a mind of its own, the trunk sways under them, and the coils ripple. Each neck runs down inside the trunk, so it can be thrown out and drawn in.
# python litan_moves.py STAR [clip,clip]
import sys,os,json,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from laid import *
from move import figure,write
STAR=int(sys.argv[1]);tag=f'lt{STAR}';P=figure(tag);J=P.J;K=pickle.load(open(tag+'-line.pkl','rb'));TR=Laid(**K['trunk']);TR.J=J;NK=[Laid(**k) for k in K['necks']];sn=np.sin;r_=K['trunk']['r'];n_h=len(NK) or 1
for n in NK:n.J=J
if NK:TOP=K['top'][0];bq=np.asarray(K['bq']);NR=NK[0].r;HEADS=[np.asarray(h[0],float) for h in K['H']]
else:HEADS=[TR.head]
sb=np.r_[0,np.cumsum(np.linalg.norm(np.diff(TR.base,axis=0),axis=1))];bl=sb[-1]
JR={1:-4.,2:9.,3:42.}[STAR];FL={1:.20,2:.17,3:.18}[STAR]      # how far his mouths hang open at rest; how low a head may go
def shape(v):
    a,ph,sd,lie=float(v['wave'][0]),float(v['wave'][1]),float(v['side'][0]),float(v['lie'][0]);n={1:9,2:9,3:14}[STAR]
    def f(P_,O):
        en=smooth(sb,0,.6)*(1-smooth(sb,bl-1.3,bl-.5));w=sn(sb/bl*n-ph);T=n_(np.gradient(P_,axis=0));s=n_(np.cross(T,O));P_=P_+O*(a*np.maximum(w,-.05)*en)[:,None]+s*(sd*sn(sb/bl*n*.8-ph)*en)[:,None]
        up=smooth(sb,bl-1.1,bl);P_=P_+np.outer(up,np.asarray(v['hd'],float))*.42;tl=1-smooth(sb,0,1.0);P_=P_+np.outer(tl,[float(v['tail'][0]),0,float(v['tail'][0])*.5])
        if lie>0:P_=P_-np.outer(tl*smooth(P_[:,1],.25,.5),[0,1,0])*(P_[:,1:2]-.10)*lie
        return P_,O
    return f
def put(v,G,X):
    TR.pose(G,X,v['hd'],v['look'],shape(v),float(v['h0'][6])+JR if not NK else 0.)
    if NK:
        C,T,D,k,R=TR.rope(v['hd'],v['look'],shape(v));p,t,d=TR.sample(C,T,D,k,bq)
        for i,n in enumerate(NK):
            h=v[f'h{i}'].copy();h[:3]+=v['hd']*float(v['ride'][0]);y=HEADS[i][1]+h[1];h[1]=FL+np.logaddexp(0,(y-FL)/.05)*.05-HEADS[i][1];b,o=footing(p,t,d,HEADS[i],np.asarray(TOP),r_);n.pose(G,X,h[:3],h[3:6],lambda *_:(b,o),float(h[6])+JR)
    G['hips']=np.eye(3);X['hips']=J['hips'].copy();M=v['move'];T=eu(v['tip'])
    for b in P.B:
        if b in G and b not in('root',):G[b]=T@G[b];X[b]=T@X[b]+M
    for i in range(3):
        a=f'bud{i}_1'
        if a not in J:break
        u=P.UP[a];w=v['bud'];ph=i*2.1;G[a]=G[u]@eu((float(w[0])*sn(float(w[1])+ph),float(w[0])*1.3*sn(float(w[1])*1.+ph+1.),0));X[a]=X[u]+G[u]@(J[a]-J[u]);b=f'bud{i}_2';G[b]=G[a]@eu((float(w[0])*.8*sn(float(w[1])+ph-1.),float(w[0])*1.6*sn(float(w[1])+ph-.6),0));X[b]=X[a]+G[a]@(J[b]-J[a]);c=f'bud{i}_jaw';G[c]=G[b]@eu((float(w[2]),0,0));X[c]=X[b]+G[b]@(J[c]-J[b])
    for b,k in (('ship',1),('wreck',-1)):
        if b in J:G[b]=T@eu((float(v['rock'][0])*k,0,float(v['rock'][1])));X[b]=T@J[b]+M
Z7=(0,)*7;ST=dict(hd=(0,0,0),look=(0,0,0),wave=(0,0),side=(0,),lie=(0,),tail=(0,),ride=(.55,),bud=(0,0,0),rock=(0,0),tip=(0,0,0),move=(0,0,0),**{f'h{i}':Z7 for i in range(n_h)})
Mv=Loose(P,ST,put);C={}
def alive(n=1,a=1.):
    def f(u,v):
        w=sn(tau*u*n);amp=.030*a*(1 if STAR>1 else .5)
        for i in range(n_h):
            p=i*2.4;m=1+(i%2)*(n>1)*0;h=v[f'h{i}'];h[:3]+=A_([sn(tau*u*n*m+p),.8*sn(tau*u*n*m+p+1.4),sn(tau*u*n*m+p+2.5)])*amp;h[3:6]+=A_([2.2*sn(tau*u*n*m+p+.6),3.4*sn(tau*u*n*m+p-.7),2.*sn(tau*u*n*m+p)])*a;h[6]+=(3.*sn(tau*u*n*m+p-1.2)+2)*a*(STAR>1)+1.5*a*(1+w)*(STAR==1)
        v['hd']=v['hd']+A_([.012*w,.012*sn(tau*u*n-.8),.010*w])*a;v['wave']=A_([v['wave'][0]+.012*a,v['wave'][1]+tau*u*n]);v['bud']=v['bud']+A_([7.*a,tau*u*n,6.*a*(1+sn(tau*u*n*2))]);v['rock']=v['rock']+A_([.8*w,.8*sn(tau*u*n+1)])*a
    return f
def idle(u,v):
    alive(2)(u,v);w=sn(tau*u);z=np.cos(tau*u);v['hd']=v['hd']+A_([.055*w,.012*sn(2*tau*u),.02*z]);v['tail']=A_([.05*sn(tau*u*2+1)])
    for i in range(n_h):p=i*1.9;h=v[f'h{i}'];h[:3]+=A_([.055*sn(tau*u+p),.035*sn(tau*u+p+2),.050*sn(tau*u+p+1)]);h[3:6]+=A_([4*sn(tau*u+p+.5),9*sn(tau*u+p-.6),4*sn(tau*u+p+1)])
def walk(u,v):
    alive(1,.7)(u,v);w=sn(tau*u);z=np.cos(tau*u);v['wave']=A_([.030,tau*u]);v['side']=A_([.045]);v['hd']=v['hd']+A_([.10*w,.03*sn(2*tau*u),.10+.03*z]);v['look']=v['look']+A_([3*z,0,-6*w]);v['tail']=A_([.09*sn(tau*u+1)]);v['move']=A_([.03*z,.012*(1+sn(2*tau*u)),0]);v['rock']=A_([3*sn(2*tau*u),2.5*w])
    for i in range(n_h):h=v[f'h{i}'];h[:3]+=A_([.05*sn(tau*u-.6-i*.5),.04*sn(2*tau*u-1-i),.08+.05*sn(tau*u-i)]);h[3:6]+=A_([4*sn(2*tau*u-i),-8*sn(tau*u-.5-i*.4),4*w])
C['idle']=(4.8,[(0,{}),(1,{})],idle,True);C['walk']=(1.3,[(0,{}),(1,{})],walk,True)
# a bite by any head: it draws back, opens, is thrown at what stands before him, shuts, and comes home
BZ={1:1.02,2:1.12,3:1.38}[STAR];BY={1:.62,2:.66,3:.86}[STAR]
def to(i,x,y,z,nod,turn,lean,jaw):q=A_([x,y,z])-HEADS[i];return (*q,nod,turn-(K['H'][i][1][1] if NK else 0)*1.,lean,jaw-JR)
def bite(i,s=1,t0=0.,x=None,y=None,wide=48):
    h=HEADS[i];x=h[0]*.34 if x is None else x;back=(h[0]*.10+.06*s,.13,-.34 if NK else -.36,-14,8*s,8*s)
    return [(.25+t0,(*back,wide*.35-JR*.3)),(.34+t0,(back[0]*1.1,.16,back[2]*1.12,-20,9*s,9*s,wide-JR)),(.45+t0,to(i,x,(y or BY)+.02,BZ,16,-x*22,-8*s,wide+4)),(.505+t0,to(i,x*.95,(y or BY)-.05,BZ+.04,26,-x*22,-12*s,-3)),(.64+t0,tuple(A_(to(i,x,y or BY,BZ,14,0,6*s,4))*.55)),]
def strike(D,hits,trunk=1.,side=0.,buds=0):      # hits: {head: its bite}. The trunk is thrown after them, and the others flinch back out of the way
    times=sorted({t for h in hits.values() for t,_ in h});K_=[(0,{})]
    for t in times:
        q={};lead=min(.5+0*t,t);
        for i,h in hits.items():ts=[0]+[a for a,_ in h]+[1.];vs=[Z7]+[b for _,b in h]+[Z7];q[f'h{i}']=tuple(np.interp(t,ts,A_(vs)[:,k]) for k in range(7))
        f=np.interp(t,[0,.32,.47,.54,.75,1],[0,-1,1,1.05,.4,0]);
        if NK:q['hd']=(side*.07*f*trunk,-.05*max(f,0)*trunk,.16*f*trunk);q['look']=(8*f*trunk,0,-4*side*f)
        else:q['hd']=q['h0'][:3];q['look']=q['h0'][3:6]
        for i in range(n_h):
            if i not in hits:q[f'h{i}']=(HEADS[i][0]*.12*max(f,0),.04*f,-.10*f,-6*f,HEADS[i][0]*10*f,0,8*max(f,0))
        if buds:q['bud']=(0,0,14*max(f,0))
        q['tail']=(-.12*f,);q['rock']=(2.5*f,0);K_.append((t,q))
    return D,K_+[(1,{})]
def clip(n,D,hits,**k):D,q=strike(D,hits,**k);C[n]=(D,q,alive(1,.35),False)
if STAR==1:
    clip('attack',1.1,{0:bite(0,1)},buds=1);clip('attack2',1.1,{0:bite(0,-1)},buds=1)
    up=bite(0,1,wide=54);up[0]=(.27,(0,.26,-.22,-24,0,0,16));up[1]=(.36,(0,.32,-.26,-32,0,0,56));clip('attack4',1.3,{0:up},buds=1)
    C['attack3']=(1.2,[(0,{}),(.25,dict(hd=(.42,.05,-.05),look=(6,46,18),h0=(0,)*6+(16,))),(.33,dict(hd=(.46,.06,-.06),look=(8,50,22),h0=(0,)*6+(50,))),(.46,dict(hd=(-.02,-.66,.62),look=(12,-6,-12),h0=(0,)*6+(54,),bud=(0,0,14))),(.55,dict(hd=(-.36,-.45,.42),look=(8,-40,-22),h0=(0,)*6+(8,))),(.72,dict(hd=(-.18,-.16,.14),look=(4,-16,-6))),(1,{})],alive(1,.3),False)
elif STAR==2:
    clip('attack',1.1,{0:bite(0,1)});clip('attack2',1.1,{1:bite(1,1),3:bite(3,-1,.06,x=-.45,y=.74)},side=1);clip('attack3',1.2,{2:bite(2,-1),0:bite(0,1,.07)},side=-1);clip('attack4',1.3,{0:bite(0,1,.03),1:bite(1,1),2:bite(2,-1,.05),3:bite(3,-1,.02,y=.62)},trunk=1.25)
else:
    clip('attack',1.1,{3:bite(3,1),0:bite(0,1,.06)});clip('attack2',1.15,{1:bite(1,1,.04),5:bite(5,1),4:bite(4,-1,.08)},side=1);clip('attack3',1.15,{2:bite(2,-1,.05),6:bite(6,-1)},side=-1);clip('attack4',1.3,{i:bite(i,1-2*(i%2),.012*((i*3)%7)) for i in range(7)},trunk=1.25)
# Seven Heads: they all rear and open together, then come down one after another like waves on a shore
def rear(k=1.,jaw=50,z=-.16):return {f'h{i}':(HEADS[i][0]*.16*k,.20*k,z*k,-16*k,HEADS[i][0]*8*k,0,(jaw-JR)*min(1,k)) for i in range(n_h)}
if STAR==1:C['cast']=(1.8,[(0,{}),(.16,dict(hd=(0,-.10,.02),look=(14,0,0),bud=(0,0,6))),(.34,dict(hd=(0,.24,-.22),look=(-26,0,0),h0=(0,)*6+(56,),bud=(4,0,34))),(.42,dict(hd=(0,.27,-.25),look=(-30,0,0),h0=(0,)*6+(60,),bud=(4,0,38))),(.50,dict(hd=(-.05,-.74,.64),look=(22,-5,-6),h0=(0,)*6+(56,),bud=(4,0,34))),(.545,dict(hd=(-.05,-.80,.67),look=(30,-6,-10),h0=(0,)*7,bud=(0,0,0))),(.68,dict(hd=(.10,-.34,.24),look=(4,12,8),h0=(0,)*6+(36,),bud=(0,0,20))),(1,{})],alive(2,.5),False)
else:
    order=[0,1,2,3] if STAR==2 else [3,5,6,1,2,4,0];K_=[(0,{}),(.14,dict(hd=(0,-.10,.02),look=(5,0,0),**{f'h{i}':(-HEADS[i][0]*.12,-.10,.06,14,0,0,-JR*.6) for i in range(n_h)})),(.30,dict(hd=(0,.09,-.12),look=(-8,0,0),**rear(1.,54))),(.38,dict(hd=(0,.10,-.14),look=(-9,0,0),**rear(1.1,58)))]
    for t in np.linspace(.44,.80,10):
        q={}
        for j,i in enumerate(order):
            t0=.43+.036*j*(7/len(order))**.6;h=HEADS[i];ts=[0,t0,t0+.055,t0+.085,t0+.20,1];vs=[rear(1.1,58)[f'h{i}']]*2+[to(i,h[0]*.42,BY+.02,BZ,16,-h[0]*12,0,52),to(i,h[0]*.40,BY-.05,BZ+.04,26,-h[0]*12,0,-3),tuple(A_(to(i,h[0]*.4,BY,BZ,10,0,0,14))*.35),Z7];q[f'h{i}']=tuple(np.interp(t,ts,A_(vs)[:,k]) for k in range(7))
        f=np.interp(t,[.38,.48,.70,.80],[-.8,1,1,.5]);q['hd']=(.05*sn(t*40),-.05*max(f,0),.17*f);q['look']=(8*f,0,3*sn(t*40));q['rock']=(3*sn(t*60),0);K_.append((float(t),q))
    C['cast']=(1.9,K_+[(1,{})],alive(2,.4),False)
def allh(f):return {f'h{i}':f(i,HEADS[i]) for i in range(n_h)}
if STAR==1:
    C['hit']=(.5,[(0,{}),(.24,dict(hd=(-.10,.0,-.26),look=(-18,-18,14),h0=(0,)*6+(26,),bud=(0,0,14))),(.56,dict(hd=(-.03,0,-.06),look=(-4,-5,4))),(1,{})],alive(1,0.),False);C['hit2']=(.55,[(0,{}),(.27,dict(hd=(.15,-.14,-.10),look=(20,18,-14))),(.57,dict(hd=(.04,-.04,-.03),look=(7,5,-4))),(1,{})],alive(1,0.),False)
    C['salute']=(2.4,[(0,{}),(.30,dict(hd=(0,-.34,.16),look=(34,0,0))),(.60,dict(hd=(0,-.35,.16),look=(36,0,0))),(.84,dict(hd=(0,.04,0),look=(-5,0,0))),(1,{})],alive(2,.5),False)
else:
    C['hit']=(.5,[(0,{}),(.24,dict(hd=(-.06,.0,-.13),look=(-6,0,5),rock=(3,0),**allh(lambda i,h:(h[0]*.08-.05,.03,-.12-.03*(i%3),-14,-10+6*(i%3),10,16)))),(.56,dict(hd=(-.01,0,-.03),**allh(lambda i,h:(0,0,-.03,-3,-2,2,5)))),(1,{})],alive(1,0.),False);C['hit2']=(.55,[(0,{}),(.27,dict(hd=(.07,-.07,-.06),look=(5,0,-6),rock=(-3,0),**allh(lambda i,h:(.05,-.09,-.06-.03*(i%2),18,12-7*(i%3),-10,2)))),(.57,dict(hd=(.02,-.02,-.01),**allh(lambda i,h:(.01,-.03,-.01,6,3,-3,0)))),(1,{})],alive(1,0.),False)
    C['salute']=(2.4,[(0,{}),(.30,dict(hd=(0,-.08,.06),look=(5,0,0),**allh(lambda i,h:(0,-.22,.10,32,-h[0]*14,0,-JR)))),(.60,dict(hd=(0,-.08,.06),look=(5,0,0),**allh(lambda i,h:(0,-.23,.10,34,-h[0]*14,0,-JR)))),(.84,allh(lambda i,h:(0,.03,0,-5,0,0,0))),(1,{})],alive(2,.5),False)
def roar(u,v):
    alive(2,.4)(u,v);a=smooth(A_(u),.24,.34)*(1-smooth(A_(u),.72,.84))
    for i in range(n_h):h=v[f'h{i}'];h[3:6]+=A_([1.8*sn(u*84+i),3.*sn(u*52+2*i),2.4*sn(u*47+i)])*a;h[6]+=2.5*a*sn(u*93+i)
    if not NK:v['look']=v['look']+v['h0'][3:6]
if STAR==1:
    C['display']=(2.9,[(0,{}),(.16,dict(hd=(0,-.18,.04),look=(20,0,0))),(.34,dict(hd=(0,.26,-.10),look=(-22,-10,0),h0=(0,)*6+(54,),bud=(4,0,36))),(.52,dict(hd=(.14,.28,-.08),look=(-18,18,6),h0=(0,)*6+(56,),bud=(4,0,36))),(.70,dict(hd=(-.14,.26,-.08),look=(-16,-16,-6),h0=(0,)*6+(50,),bud=(4,0,30))),(.86,dict(hd=(0,-.03,0),look=(6,0,0))),(1,{})],roar,False);C['taunt']=(2.0,[(0,{}),(.20,dict(hd=(0,.08,-.24),look=(-8,0,0),h0=(0,)*6+(12,))),(.36,dict(hd=(0,-.26,.30),look=(4,-10,10),h0=(0,)*6+(54,),bud=(5,0,34))),(.68,dict(hd=(0,-.26,.32),look=(4,12,-10),h0=(0,)*6+(50,),bud=(5,0,34))),(1,{})],roar,False)
    C['watch']=(3.6,[(0,{}),(.20,dict(hd=(-.18,.04,.0),look=(2,-44,8))),(.40,dict(hd=(-.20,.07,.0),look=(-4,-48,-5))),(.62,dict(hd=(.18,.04,.0),look=(2,44,-8))),(.80,dict(hd=(.20,.07,.0),look=(-4,48,5))),(1,{})],alive(2),False)
else:
    C['display']=(2.9,[(0,{}),(.16,dict(hd=(0,-.10,.02),look=(5,0,0),**allh(lambda i,h:(-h[0]*.18,-.14,.05,18,0,0,-JR*.7)))),(.34,dict(hd=(0,.10,-.06),look=(-6,0,0),**rear(1.15,56,-.06))),(.52,dict(hd=(.08,.11,-.06),look=(-6,0,-4),**rear(1.25,58,-.04))),(.70,dict(hd=(-.08,.10,-.06),look=(-6,0,4),**rear(1.1,54,-.06))),(.86,allh(lambda i,h:(0,-.03,0,6,0,0,0))),(1,{})],roar,False)
    C['taunt']=(2.0,[(0,{}),(.20,dict(hd=(0,.03,-.10),look=(-5,0,0),**rear(.5,30))),(.36,dict(hd=(0,-.06,.16),look=(9,0,0),**allh(lambda i,h:(-h[0]*.10,-.10,.24,4,-h[0]*18,8*(-1)**i,50-JR)))),(.68,dict(hd=(0,-.06,.17),look=(9,0,0),**allh(lambda i,h:(-h[0]*.08,-.10,.25,4,-h[0]*10,-8*(-1)**i,46-JR)))),(1,{})],roar,False)
    C['watch']=(3.6,[(0,{}),(.20,dict(hd=(-.07,.02,0),look=(0,0,4),**allh(lambda i,h:(-.06,.03,0,2,-34+8*(i%3),5,-4)))),(.40,dict(hd=(-.07,.03,0),look=(0,0,4),**allh(lambda i,h:(-.07,.05,0,-4,-38+12*(i%3),-4,-2)))),(.62,dict(hd=(.07,.02,0),look=(0,0,-4),**allh(lambda i,h:(.06,.03,0,2,34-8*(i%3),-5,-4)))),(.80,dict(hd=(.07,.03,0),look=(0,0,-4),**allh(lambda i,h:(.07,.05,0,-4,38-12*(i%3),4,-2)))),(1,{})],alive(2),False)
def dying(u,v):
    alive(1,.3*(1-smooth(A_(u),.4,.6)))(u,v);a=smooth(A_(u),.06,.14)*(1-smooth(A_(u),.30,.44))
    for i in range(n_h):v[f'h{i}'][3:6]+=A_([2*sn(u*110+i),4*sn(u*90+2*i),3*sn(u*97+i)])*a
if STAR==1:e=A_([-.28,.21,.98])-HEADS[0];C['death']=(2.0,[(0,{}),(.14,dict(hd=(.08,.22,-.16),look=(-32,14,12),h0=(0,)*6+(50,),bud=(5,0,30))),(.32,dict(hd=(-.12,.24,-.14),look=(-24,-18,-16),h0=(0,)*6+(40,),bud=(8,0,24))),(.52,dict(hd=tuple(e*.55+A_([0,.16,0])),look=(22,-10,-12),h0=(0,)*6+(24,),bud=(3,0,10))),(.64,dict(hd=tuple(e),look=(4,-26,-24),h0=(0,)*6+(24,),lie=(1.,))),(.71,dict(hd=tuple(e+A_([0,.05,0])),look=(-6,-24,-20),h0=(0,)*6+(14,),lie=(1.,))),(.79,dict(hd=tuple(e),look=(4,-26,-24),h0=(0,)*6+(20,),lie=(1.,))),(1,dict(hd=tuple(e),look=(4,-26,-25),h0=(0,)*6+(22,),lie=(1.,)))],dying,False)
else:
    LIE={2:[(.12,.70,.90,50,8,10),(-.78,.34,.92,34,-24,24),(.86,.52,.70,40,34,-26),(-.52,.44,1.00,30,-12,-20)],3:[(.05,.92,1.06,58,4,8),(-.80,.66,1.08,46,-26,20),(.98,.66,.92,46,36,-20),(.38,.66,1.10,48,12,16),(-1.24,.74,.60,44,-54,16),(-.46,.52,1.14,42,-14,-22),(.98,.56,.92,44,30,22)]}[STAR];sink=(0,-.34,.20) if STAR==2 else (0,-.42,.22)
    def fall(k,b,j):return allh(lambda i,h:(*((A_(LIE[i][:3])-h)*k+A_([0,b*(1+.3*(i%3)),0])),*(A_([LIE[i][3],LIE[i][4]-K['H'][i][1][1],LIE[i][5]])*k),(j-JR)*min(1,k*1.2)))
    C['death']=(2.2,[(0,{}),(.13,dict(hd=(.05,.08,-.10),look=(-6,0,-4),**rear(1.1,54))),(.30,dict(hd=(-.06,.06,-.08),look=(-5,0,5),**rear(.9,44))),(.50,dict(hd=tuple(A_(sink)*.55),look=(10,0,0),ride=(0.,),**fall(.55,.12,26))),(.62,dict(hd=sink,look=(22,0,0),lie=(1.,),ride=(0.,),rock=(4,0),**fall(1.,0,20))),(.69,dict(hd=tuple(A_(sink)+[0,.03,0]),look=(20,0,0),lie=(1.,),ride=(0.,),**fall(1.,.04,14))),(.77,dict(hd=sink,look=(22,0,0),lie=(1.,),ride=(0.,),**fall(1.,0,20))),(1,dict(hd=sink,look=(22,0,0),lie=(1.,),ride=(0.,),**fall(1.,0,22)))],dying,False)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    def one(n):
        T,k,e,l=C[n]
        if STAR==1:      # one head: what the head does, the neck does
            k=[(t,q) for t,q in k]
        return n,Mv.clip(T,k,e,l)
    todo=sys.argv[2].split(',') if len(sys.argv)>2 else list(C)
    with ProcessPoolExecutor(2,mp_context=mp.get_context('fork')) as ex:R=dict(ex.map(one,todo))
    if NK:      # no neck may be pulled right out of the trunk
        for n,(T,k,e,l) in C.items():
            for t,q in k:
                for i,N in enumerate(NK):
                    if f'h{i}' in q:
                        h=A_(q[f'h{i}'][:3])+A_(q.get('hd',(0,0,0)))*q.get('ride',(.55,))[0];C_=TR.rope(A_(q.get('hd',(0,0,0))),A_(q.get('look',(0,0,0))));b=TR.sample(*C_[:4],bq);bb,oo=footing(*b,HEADS[i],np.asarray(TOP),r_);x=N.rope(h,A_(q[f'h{i}'][3:6]),lambda *_:(bb,oo))[3][-1]-N.L
                        if x>.62:print(n,t,'head',i,'pulled',round(x,2))
    write(tag,C,R,J,slide=[b for b in P.B if P.UP[b]=='root' and b!='hips'])
