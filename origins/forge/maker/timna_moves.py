# How the Copper Snake moves: it pours itself along the ground, or stands up out of the smelter with its hood wide. When the head is thrown the body runs after it.
# python timna_moves.py STAR [clip,clip]
import sys,os,json,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from laid import *
from move import figure,write
STAR=int(sys.argv[1]);tag=f'tm{STAR}';P=figure(tag);J=P.J;K=pickle.load(open(tag+'-line.pkl','rb'));SN=Laid('',**{k:K[k] for k in ('base','out','head','look','r','L','n','a','b')});SN.J=J;sn=np.sin;r_=K['r'];sb=np.r_[0,np.cumsum(np.linalg.norm(np.diff(SN.base,axis=0),axis=1))];bl=sb[-1];kl=SN.names[-5]
Td=lambda q:n_(A_([np.interp(q,SN.S.t,SN.S.T[:,i]) for i in range(3)]));HT=Td(SN.L-.50)
def shape(v):
    a,ph,sd,lie=float(v['wave'][0]),float(v['wave'][1]),float(v['side'][0]),float(v['lie'][0]);n={1:9.5,2:13,3:12}[STAR]
    def f(P_,O):
        en=smooth(sb,0,.5)*(1-.75*smooth(sb,bl-.45,bl));w=sn(sb/bl*n-ph);T=n_(np.gradient(P_,axis=0));s=n_(np.cross(T,O));P_=P_+O*(a*np.maximum(w,-.1)*en)[:,None]+s*(sd*sn(sb/bl*n*.8-ph)*en)[:,None]
        if lie>0:
            if STAR<3:c=P_*[1,0,1];q=c*(1.+.16*lie)+[0,1,0]*np.minimum(P_[:,1:2],r_*(1.+.9*smooth(P_[:,1:2],r_*1.3,r_*2.6)));P_=P_*(1-lie)+q*lie
            else:P_=P_-[0,.10*lie,0]*smooth(sb,bl*.35,bl*.5)[:,None]
        return P_,O
    return f
def put(v,G,X):
    if STAR==1:v['hd']=A_(v['hd'],float);y=v['hd'][1];lo=.165-J['head'][1];v['hd'][1]=lo+np.logaddexp(0,(y-lo)/.03)*.03      # its chin stays off the ground
    SN.pose(G,X,v['hd'],v['look'],shape(v),float(v['jaw'][0]));G['hips']=np.eye(3);X['hips']=J['hips'].copy();T=eu(v['tip']);M=v['move']
    for k,m in (('L',1),('R',-1)):
        b='hood'+k
        if b in J:X[b]=X[kl]+G[kl]@(J[b]-J[kl]);G[b]=G[kl]@Rt.from_rotvec(HT*np.radians(-m*float(v['hood'][0]))).as_matrix()
    if 'kiln' in J:G['kiln']=np.eye(3);X['kiln']=J['kiln'].copy()
    for b in P.B:
        if b!='root' and b not in('cloth','spill'):G[b]=T@G[b];X[b]=T@X[b]+M
    if 'cloth' in J:G['cloth']=eu((0,float(v['rug'][0]),0));X['cloth']=J['cloth']+[0,0,0]
    if 'spill' in J:G['spill']=np.eye(3);X['spill']=J['spill']-[0,.25*float(v['dry'][0]),0]
Mv=Loose(P,dict(hd=(0,0,0),look=(0,0,0),jaw=(-5,),wave=(0,0),side=(0,),lie=(0,),hood=(0,),rug=(0,),dry=(0,),tip=(0,0,0),move=(0,0,0)),put)
F={1:.80,2:.92,3:1.05}[STAR];C={}
def H(hd=(0,0,0),look=(0,0,0),jaw=-5,**q):return dict(hd=tuple(np.array(hd)*F),look=look,jaw=(jaw,),**{k:(x if isinstance(x,tuple) else (x,)) for k,x in q.items()})
def alive(n=1,a=1.):
    def f(u,v):
        w=sn(tau*u*n);z=sn(tau*u*n-1.1);v['hd']=v['hd']+A_([.020*sn(tau*u*n-.6),.022*w,.016*z])*F*a;v['look']=v['look']+A_([2.*z,2.5*sn(tau*u*n-1.6),1.5*w])*a;v['jaw']=v['jaw']+1.2*a*(1+z);v['wave']=A_([v['wave'][0]+.010*a,v['wave'][1]+tau*u*n]);v['hood']=v['hood']+2.5*a*w
    return f
def idle(u,v):
    alive(2)(u,v);w=sn(tau*u);z=np.cos(tau*u);v['hd']=v['hd']+A_([.10*w,.03*sn(2*tau*u+.5),.03*z])*F;v['look']=v['look']+[3*sn(2*tau*u),14*sn(tau*u-.5),-6*w];v['side']=A_([.018 if STAR<3 else 0.]);v['wave']=A_([.010,tau*u*2]);k=max(0,sn(tau*u*2-1.))**6*0;v['hood']=v['hood']+5*sn(tau*u-1)
def walk(u,v):
    alive(1,.6)(u,v);w=sn(tau*u);z=np.cos(tau*u)
    if STAR<3:v['wave']=A_([.012,tau*u]);v['side']=A_([.10 if STAR==1 else .055]);v['hd']=v['hd']+A_([.12*w,.03*sn(2*tau*u),.12+.04*sn(2*tau*u+1)])*F;v['look']=v['look']+[4*sn(2*tau*u-.8),-13*w,7*z];v['rug']=A_([3.*w]);v['move']=A_([.03*z,0,0]);return
    h=abs(w)**1.4;v['move']=A_([.05*w,.075*h,0]);v['tip']=A_([2.5*sn(2*tau*u+.6),6*z,5.5*w]);v['wave']=A_([.018,tau*u]);v['hd']=v['hd']+A_([-.12*w,-.05*h,.12+.04*sn(2*tau*u)])*F;v['look']=v['look']+[5*sn(2*tau*u-.8),-6*w,-6*w];v['dry']=A_([1.]);v['hood']=v['hood']-4*h
C['idle']=(4.8,[(0,{}),(1,{})],idle,True);C['walk']=(1.2,[(0,{}),(1,{})],walk,True)
Y={1:-.16,2:-.50,3:-.62}[STAR];Z={1:.62,2:.74,3:.88}[STAR];t3=STAR==3
def bite(s):return [(0,{}),(.25,H((.14*s,.16 if STAR<3 else .06,-.34),(-10,16*s,10*s),12,hood=10,tip=(-3*t3,0,0))),(.34,H((.15*s,.19 if STAR<3 else .08,-.40),(-16,16*s,10*s),44,hood=14,tip=(-4*t3,0,0))),(.45,H((-.04*s,Y,Z),(14,-6*s,-6*s),52,hood=-16,tip=(5*t3,0,0))),(.50,H((-.05*s,Y-.03,Z+.03),(22,-8*s,-12*s),-5,hood=-18,tip=(5.5*t3,0,0))),(.63,H((-.02*s,Y*.6,Z*.55),(12,-4*s,10*s),8,hood=-5,tip=(2*t3,0,0))),(1,{})]
C['attack']=(1.1,bite(1),alive(1,.3),False);C['attack2']=(1.1,bite(-1),alive(1,.3),False)
C['attack3']=(1.2,[(0,{}),(.25,H((.52,.06,-.06),(8,52,20),16,hood=10)),(.33,H((.56,.08,-.08),(10,56,24),44,hood=14)),(.46,H((-.04,Y*.85,Z*.95),(12,-8,-14),50,hood=-14)),(.56,H((-.44,Y*.55,Z*.60),(8,-46,-24),14,hood=-10)),(.72,H((-.24,Y*.2,Z*.2),(4,-20,-6),6)),(1,{})],alive(1,.3),False)
C['attack4']=(1.3,[(0,{}),(.27,H((0,.44 if STAR<3 else .22,-.20),(-22,0,0),24,hood=16)),(.38,H((0,.50 if STAR<3 else .26,-.26),(-30,0,0),50,hood=22,tip=(-4*t3,0,0))),(.50,H((0,Y*1.15,Z*.92),(50,0,0),46,hood=-20,tip=(7*t3,0,0))),(.55,H((0,Y*1.18,Z*.92),(54,0,0),-5,hood=-20,tip=(7*t3,0,0))),(.70,H((0,Y*.7,Z*.55),(28,4,6),8,tip=(3*t3,0,0))),(1,{})],alive(1,.3),False)
# Bright Bite: it winds back until it shakes, flashes across everything in front of it, and holds the last one
def coil_(u,v):alive(1,.3)(u,v);a=smooth(A_(u),.12,.28)*(1-smooth(A_(u),.36,.40));v['hd']=v['hd']+A_([.008*sn(u*150),.006*sn(u*131),0])*a;v['side']=v['side']+.014*a*sn(u*120)
C['cast']=(1.7,[(0,{}),(.14,H((.30,.10,-.22),(-4,30,14),10,hood=10)),(.30,H((.50,.26 if STAR<3 else .14,-.38),(-12,48,22),34,hood=24,tip=(-3*t3,5*t3,0),side=.03)),(.38,H((.52,.28 if STAR<3 else .15,-.40),(-14,50,22),54,hood=26,tip=(-4*t3,5*t3,0),side=.03)),(.47,H((.14,Y*.92,Z*1.04),(14,14,8),56,hood=-18,tip=(6*t3,0,0))),(.55,H((-.42,Y*.86,Z*.86),(12,-34,-22),50,hood=-20,tip=(5*t3,-5*t3,0))),(.60,H((-.46,Y*.84,Z*.80),(14,-38,-26),-5,hood=-18,tip=(4*t3,-5*t3,0))),(.74,H((-.18,.18,-.02),(-18,-10,-4),20,hood=20)),(.86,H((-.04,.14,0),(-10,-3,0),6,hood=16)),(1,{})],coil_,False)
C['hit']=(.5,[(0,{}),(.24,H((-.12,.02,-.30),(-20,-20,16),26,hood=-14,tip=(-4*t3,-3*t3,2*t3))),(.56,H((-.03,0,-.08),(-4,-6,4),10,hood=-4)),(1,{})],alive(1,.0),False)
C['hit2']=(.55,[(0,{}),(.27,H((.18,-.14,-.14),(24,20,-16),6,hood=-18,tip=(-3*t3,4*t3,-3*t3))),(.57,H((.05,-.05,-.04),(9,6,-4),4,hood=-5)),(1,{})],alive(1,.0),False)
C['salute']=(2.4,[(0,{}),(.30,H((0,-.24,.14),(40,0,0),-5,hood=-12)),(.60,H((0,-.25,.14),(42,0,0),-5,hood=-12)),(.84,H((0,.05,0),(-5,0,0),2,hood=6)),(1,{})],alive(2,.5),False)
def roar(u,v):alive(2,.4)(u,v);a=smooth(A_(u),.24,.34)*(1-smooth(A_(u),.72,.84));v['look']=v['look']+A_([1.8*sn(u*84),3.*sn(u*52),2.4*sn(u*47)])*a;v['jaw']=v['jaw']+2.5*a*sn(u*93);v['hood']=v['hood']+5*a*sn(u*60)
UPY=.44 if STAR<3 else .20
C['display']=(2.9,[(0,{}),(.16,H((0,-.16,.04),(22,0,0),-5,hood=-20)),(.34,H((0,UPY,-.10),(-22,-10,0),50,hood=22)),(.52,H((.16,UPY*1.05,-.08),(-18,20,6),52,hood=26)),(.70,H((-.16,UPY,-.08),(-16,-18,-6),46,hood=24)),(.86,H((0,-.04,0),(8,0,0),6)),(1,{})],roar,False)
C['taunt']=(2.0,[(0,{}),(.20,H((0,.10,-.30),(-8,0,0),12,hood=8)),(.36,H((0,-.12,.36),(4,-10,10),50,hood=24)),(.68,H((0,-.12,.38),(4,12,-10),46,hood=24)),(1,{})],roar,False)
C['watch']=(3.6,[(0,{}),(.20,H((-.22,.08,.02),(2,-46,8),1)),(.40,H((-.24,.12,.02),(-4,-50,-5),3,hood=8)),(.62,H((.22,.08,.02),(2,46,-8),1)),(.80,H((.24,.12,.02),(-4,50,5),3,hood=8)),(1,{})],alive(2),False)
HD=J['head'];end,le={1:((.34,.20,.92),(4,30,34)),2:((-.10,.235,1.02),(6,-24,30)),3:((-.10,.40,.98),(74,-8,10))}[STAR];down=(A_(end)-HD)/F
def dying(u,v):alive(1,.3*(1-smooth(A_(u),.4,.6)))(u,v);a=smooth(A_(u),.06,.14)*(1-smooth(A_(u),.30,.44));v['look']=v['look']+A_([2*sn(u*110),4*sn(u*90),3*sn(u*97)])*a;v['side']=v['side']+.05*a*sn(u*38)*(STAR<3)
L2=tuple(A_(le)*[1,.8,1]+[-14,0,-4])
C['death']=(2.0,[(0,{}),(.14,H((.08,UPY*.7,-.18),(-34,14,12),48,hood=20)),(.32,H((-.12,UPY*.8,-.16),(-26,-18,-16),38,hood=-8)),(.52,H(down*.55+A_([0,.16,0]),(24,10,12),24,hood=-30,lie=.5)),(.64,H(down,le,26,hood=-52,lie=1.)),(.71,H(down+A_([0,.055,0]),L2,14,hood=-46,lie=1.)),(.79,H(down,le,20,hood=-54,lie=1.)),(1,H(down,le,22,hood=-56,lie=1.))],dying,False)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    if len(sys.argv)<3:print('spare',[round(SN.rope(A_(h)*F)[3][-1]-SN.L,2) for h in ((0,0,0),(.5,.2,-.40))])
    def one(n):T,k,e,l=C[n];return n,Mv.clip(T,k,e,l)
    todo=sys.argv[2].split(',') if len(sys.argv)>2 else list(C)
    with ProcessPoolExecutor(2,mp_context=mp.get_context('fork')) as ex:R=dict(ex.map(one,todo))
    for n,c in R.items():
        lo=min((X[b][1]-r_*(.75 if i>4 else .1),b) for G,X in c['frames'] for i,b in enumerate(SN.names))
        if lo[0]<-.03:print(n,'low',round(lo[0],3),lo[1])
    write(tag,C,R,J,slide=[b for b in P.B if P.UP[b]=='root' and b!='hips'])
