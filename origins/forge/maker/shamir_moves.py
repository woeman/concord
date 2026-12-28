# How the Shamir moves: it is slung over its stone, and when the head is thrown the whole body runs after it. The stones move too: the boulder hops,
# the blocks shuffle over one another, the tower twists course by course, opens when it cuts, and comes down when it dies.
# python shamir_moves.py STAR [clip,clip]
import sys,os,json,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from laid import *
from move import figure,write
STAR=int(sys.argv[1]);tag=f'sh{STAR}';P=figure(tag);J=P.J;K=pickle.load(open(tag+'-line.pkl','rb'));SN=Laid('',**{k:K[k] for k in ('base','out','head','look','r','L','n','a','b')});SN.J=J;sn=np.sin;r_=K['r'];rg=np.random.default_rng(8);n_b=len(P.B)
ST=[b for b in P.B if b[:4] in ('half','bloc','loos') or (b[0]=='c' and b[1].isdigit())];IX={b:i for i,b in enumerate(ST)};ax=n_(rg.normal(size=(len(ST),3)));rn=rg.random((len(ST),4));turn=lambda i,a:Rt.from_rotvec(ax[i]*np.radians(a)).as_matrix();yaw=lambda a:eu((0,a,0));base_len=np.linalg.norm(np.diff(SN.base,axis=0),axis=1).sum();sb=np.r_[0,np.cumsum(np.linalg.norm(np.diff(SN.base,axis=0),axis=1))]
# where each stone comes to rest when all is over
END={}
for b in ST:
    i=IX[b];p=J[b];q=n_(p*[1,0,1]+[1e-3,0,1e-3])
    if STAR==1:END[b]=(p,0)
    if STAR==2:k=.35+.75*rn[i,0];h=.13 if p[1]<.2 or rn[i,1]>.25 else .38;END[b]=((p*[1,0,1]*(1. if p[1]<.2 else .35)+q*k*(.18 if p[1]<.2 else .85))+[0,h,0],0 if p[1]<.2 else 90+60*rn[i,2])
    if STAR==3:
        if b[0]=='l':END[b]=(p*[1.12,0,1.12]+[0,.06,0],140*rn[i,2])
        else:c=int(b[1:].split('_')[0]);k=.12+.95*rn[i,0]*(c/11)**.6;END[b]=(p*[1,0,1]*.75+q*k+[0,.07+.30*np.exp(-(k/.45)**2)*(.3+.7*rn[i,1]),0],(25+100*rn[i,2])*(c>1))
def shape(v):
    a,ph,out,lie=float(v['wave'][0]),float(v['wave'][1]),float(v['fly'][0]),float(v['lie'][0]);side=float(v['side'][0])
    def f(P_,O):
        w=sn(sb/base_len*(9 if STAR==1 else 15 if STAR==2 else 22)-ph);en=smooth(sb,0,.2)*(1-.5*smooth(sb,base_len-.25,base_len));s=n_(np.cross(np.gradient(P_,axis=0),O));P_=P_+O*(a*np.maximum(w,-.15)*en)[:,None]+s*(side*sn(sb/base_len*9-ph)*en)[:,None]
        if STAR==3:P_=P_+n_(O*[1,0,1])*(out*.22)
        if STAR==2:P_=P_+[0,out*.16,0]
        if lie>0:
            q=P_.copy();rad=n_(P_*[1,0,1]+1e-6);q[:,1]=r_*(1.0+(.9 if STAR>1 else .0)*np.exp(-(np.linalg.norm(P_[:,[0,2]],axis=1)/.4)**2));q=q+rad*({1:.30,2:.42,3:.38}[STAR]);P_=P_*(1-lie)+q*lie
        return P_,O
    return f
def put(v,G,X):
    SN.pose(G,X,v['hd'],v['look'],shape(v),float(v['jaw'][0]));out,ph,am,tw,cr,sp,gap=(float(v['fly'][0]),float(v['hop'][1]),float(v['hop'][0]),float(v['twist'][0]),float(v['fall'][0]),float(v['spin'][0]),float(v['gap'][0]))
    for b in ST:
        i=IX[b];p=J[b].copy();R=np.eye(3);q=n_(p*[1,0,1]+[1e-4,0,0])
        if STAR==1:m=1 if b[-1]=='1' else -1;n=n_(A_([.90,0,.38]))*m;R=Rt.from_rotvec(np.cross(UP,n)*np.radians(gap)).as_matrix();p=p+n*(gap*.0052)+[0,gap*.0010,0]
        if STAR==2:
            o=rn[i,0]*1.2+(p[0]*3.+p[1]*2.);h=max(0,sn(ph-o));low=p[1]<.2;p=p+[0,am*h*(.45 if low else 1.),0]+q*am*.5*h*(1 if low else .3);R=yaw(tw*sn(ph-o)*(1 if low else .5));p=p+q*out*(.30+.25*rn[i,1])+[0,out*(.10+(.45*rn[i,2] if not low else .22*rn[i,2])),0];R=R@turn(i,out*(20+50*rn[i,3]))
        if STAR==3:
            if b[0]=='l':a=sp*(1.25-.5*rn[i,0]);g=0 if J[b][1]<.1 and i<999 and out<.01 else 1;Ry=yaw(a);p=Ry@p+[0,(.05*sn(np.radians(sp)*2+i*2.4)+.03)*(J[b][1]>.1),0];p=p+Ry@q*out*.35+[0,out*.55*rn[i,1],0];R=Ry@turn(i,(sp*(1+2*rn[i,1]) if J[b][1]>.1 else 0)+out*120)
            else:
                c,k=map(int,b[1:].split('_'));a=tw*sn(ph-c*.55)*(c>0);Ry=yaw(a);lift=am*c/11*(1+.35*sn(ph-c*.55))+out*.030*c;p=Ry@p+[0,lift,0];e=out*(.10+.22*rn[i,0])*(c>0);p=p+Ry@q*e;R=Ry@turn(i,out*(6+16*rn[i,1])*(c>0))
        if cr>0:      # each goes in its own time, the top first
            d=.30*rn[i,3]+(.25*(1-J[b][1]/2.4) if STAR==3 else 0);t=np.clip((cr-d)/(1-.55),0,1);E,an=END[b];s=t**.8;y=p[1]+(E[1]-p[1])*t*t+(.10*np.sin(np.pi*np.clip((cr-d-.45)/.16,0,1)) if STAR>1 else 0);p=np.array([p[0]+(E[0]-p[0])*s,y,p[2]+(E[2]-p[2])*s]);R=R@turn(i,an*s)
        G[b]=R;X[b]=p
    for b in P.B:      # the light in the cuts goes out by sinking away
        if b=='core':G[b]=np.eye(3);X[b]=J[b]-[0,2.6*smooth(A_(max(cr*6,out*3)),.1,1.) if STAR==3 else .5*smooth(A_(max(cr*6,out*6)),.0,.6),0]
        if b[:3]=='cut':c=int(b[4:]);G[b]=yaw(0);X[b]=J[b]+[0,am*c/11+out*.030*(c-.5)-3*smooth(A_(cr*5),.1,1.),0]
    G['hips']=np.eye(3);X['hips']=J['hips'].copy();T=eu(v['tip']);M=v['move']
    for b in P.B:
        if b!='root':G[b]=T@G[b];X[b]=T@X[b]+M
Mv=Loose(P,dict(hd=(0,0,0),look=(0,0,0),jaw=(3,),wave=(0,0),side=(0,),fly=(0,),lie=(0,),hop=(0,0),twist=(0,),fall=(0,),spin=(0,),gap=(0,),tip=(0,0,0),move=(0,0,0)),put)
F={1:.62,2:1.,3:1.18}[STAR];C={};SPIN={1:0,2:0,3:26}[STAR];T_=[1.]
def H(hd=(0,0,0),look=(0,0,0),jaw=3,**q):return dict(hd=tuple(np.array(hd)*F),look=look,jaw=(jaw,),**{k:(x if isinstance(x,tuple) else (x,)) for k,x in q.items()})
def alive(n=1,a=1.):
    def f(u,v):
        w=sn(tau*u*n);z=sn(tau*u*n-1.1);v['hd']=v['hd']+A_([.018*sn(tau*u*n-.6),.022*w,.014*z])*F*a;v['look']=v['look']+A_([2.*z,2.5*sn(tau*u*n-1.6),1.5*w])*a;v['jaw']=v['jaw']+2.5*a*(1+w);v['wave']=v['wave']+[r_*.10*a,0];v['wave'][1]=tau*u*n
        if STAR==3:v['spin']=v['spin']+SPIN*T_[0]*u*0+8*sn(tau*u*n);v['hop']=A_([.012*a+v['hop'][0],tau*u*n]);v['twist']=v['twist']+1.0*a
        if STAR==2:v['hop']=A_([v['hop'][0],tau*u*n])
    return f
def idle(u,v):
    alive(2)(u,v);w=sn(tau*u);z=np.cos(tau*u);v['hd']=v['hd']+A_([.09*w,.03*sn(2*tau*u+.5),.03*z])*F;v['look']=v['look']+[3*sn(2*tau*u),15*sn(tau*u-.5),-6*w]
    if STAR==3:v['twist']=A_([2.2]);v['hop']=A_([.022,tau*u]);v['spin']=A_([22*sn(tau*u)])
    if STAR==2:v['hop']=A_([.012,tau*u]);v['twist']=A_([1.5])
    if STAR==1:v['gap']=A_([1.2+1.2*w])
def walk(u,v):
    alive(1,.6)(u,v);w=sn(tau*u);z=np.cos(tau*u)
    if STAR==1:      # the boulder hops, and it hangs on
        k=u*2%1;s=1 if u<.5 else -1;h=max(0,sn(np.pi*np.clip((k-.25)/.60,0,1)));q=sn(np.pi*np.clip((k-.80)/.2,0,1));v['move']=A_([0,.17*h,0]);v['tip']=A_([-8*sn(np.pi*np.clip(k/.36,0,1))+13*h-3*q,5*w,6*s*h]);v['gap']=A_([1.+7*h]);v['hd']=v['hd']+A_([.03*s*h,-.10*h+.06*q,.10*h-.04])*F;v['look']=v['look']+[14*h-8*q,4*w,-5*s*h];v['wave']=A_([.030*h,tau*k]);return
    if STAR==2:v['hop']=A_([.105,tau*u]);v['twist']=A_([11.]);v['wave']=A_([.050,tau*u]);v['side']=A_([.05]);v['hd']=v['hd']+A_([.07*w,.05*sn(2*tau*u),.10+.05*sn(2*tau*u+1)])*F;v['look']=v['look']+[6*sn(2*tau*u-.8),-8*w,5*z];return
    v['hop']=A_([.075,tau*u]);v['twist']=A_([9.]);v['wave']=A_([.035,tau*u*2]);v['hd']=v['hd']+A_([.07*w,.05*sn(2*tau*u),.12+.05*sn(2*tau*u+1)])*F;v['look']=v['look']+[6*sn(2*tau*u-.8),-8*w,5*z];v['tip']=A_([2.2*sn(2*tau*u),0,3.*w]);v['spin']=A_([26*w])
C['idle']=(4.8,[(0,{}),(1,{})],idle,True);C['walk']=(1.1 if STAR==1 else 1.25,[(0,{}),(1,{})],walk,True)
Y={1:-.12,2:-.52,3:-.50}[STAR];Z={1:.46,2:.66,3:.66}[STAR]      # where a blow lands
def bite(s):return [(0,{}),(.24,H((.10*s,.10,-.26),(-12,14*s,8*s),14,tip=(-4,0,0),gap=3)),(.33,H((.11*s,.12,-.30),(-18,14*s,8*s),42,tip=(-5,0,0),gap=4)),(.45,H((-.03*s,Y,Z),(26,-6*s,-6*s),46,tip=(6,0,0),hop=(.03,0))),(.50,H((-.05*s,Y-.02,Z+.03),(30,-8*s,-12*s),2,tip=(6.5,0,0))),(.63,H((-.02*s,Y*.6,Z*.55),(16,-4*s,10*s),8,tip=(3,0,0))),(1,{})]
C['attack']=(1.1,bite(1),alive(1,.3),False);C['attack2']=(1.1,bite(-1),alive(1,.3),False)
# it draws its cutting line across, from one side to the other
C['attack3']=(1.2,[(0,{}),(.25,H((.46,.04,.02),(6,52,20),20,tip=(0,5,-3))),(.33,H((.50,.05,.02),(8,56,24),44,tip=(0,6,-4))),(.46,H((-.06,Y*.8,Z*.9),(16,-10,-14),48,tip=(5,-3,2))),(.56,H((-.40,Y*.55,Z*.55),(10,-48,-24),40,tip=(3,-6,4))),(.72,H((-.22,Y*.2,Z*.2),(4,-20,-6),8,tip=(0,-3,1))),(1,{})],alive(1,.3),False)
# up as high as it goes, and straight down
C['attack4']=(1.3,[(0,{}),(.27,H((0,.34,-.18),(-26,0,0),24,tip=(-5,0,0),gap=4)),(.38,H((0,.40,-.22),(-34,0,0),46,tip=(-6,0,0),gap=6)),(.50,H((0,Y*1.15,Z*.86),(58,0,0),44,tip=(8,0,0),hop=(.05,0),gap=9)),(.55,H((0,Y*1.2,Z*.86),(62,0,0),4,tip=(8,0,0),gap=8)),(.70,H((0,Y*.7,Z*.55),(30,4,6),8,tip=(4,0,0),gap=3)),(1,{})],alive(1,.3),False)
# Cuts Any Stone: it draws back, the stones start out of their places, and the light goes across
def cut_(u,v):
    alive(1,.3)(u,v);a=smooth(A_(u),.05,.22)*(1-smooth(A_(u),.36,.42));v['hd']=v['hd']+A_([.006*sn(u*150),.006*sn(u*131),0])*a;v['twist']=v['twist']+0
    if STAR==3:v['spin']=v['spin']+150*smooth(A_(u),.12,.9)*0
C['cast']=(1.8,[(0,{}),(.14,H((-.24,.08,-.12),(-4,-30,-12),8,fly=.10,gap=4,tip=(-3,-4,0))),(.30,H((-.36,.22,-.26),(-14,-44,-18),30,fly=.42 if STAR>1 else 0,gap=11,tip=(-5,-7,0),spin=40)),(.36,H((-.38,.24,-.28),(-16,-46,-18),50,fly=.48 if STAR>1 else 0,gap=12,tip=(-6,-7,0),spin=50)),(.46,H((.10,Y*.9,Z*.95),(18,6,10),52,fly=.95 if STAR>1 else 0,gap=22,tip=(6,4,0),spin=80)),(.56,H((.44,Y*.6,Z*.7),(10,48,20),46,fly=1. if STAR>1 else 0,gap=22,tip=(4,8,0),spin=96)),(.72,H((.20,.10,.10),(-6,18,6),12,fly=.55 if STAR>1 else 0,gap=10,spin=106)),(.86,H((0,.04,0),(4,0,0),4,fly=-.02 if STAR>1 else 0,gap=0,spin=60)),(1,{})],cut_,False)
C['hit']=(.5,[(0,{}),(.24,H((-.10,-.04,-.24),(-20,-20,16),26,tip=(-6,-3,3),gap=5,twist=4)),(.56,H((-.03,-.01,-.06),(-4,-6,4),10,tip=(-1,0,1))),(1,{})],alive(1,.0),False)
C['hit2']=(.55,[(0,{}),(.27,H((.16,-.18,-.10),(26,20,-16),6,tip=(-4,4,-4),gap=5,twist=-4)),(.57,H((.05,-.06,-.03),(9,6,-4),4,tip=(-1,1,-1))),(1,{})],alive(1,.0),False)
C['salute']=(2.4,[(0,{}),(.30,H((0,-.30,.16),(42,0,0),0)),(.60,H((0,-.31,.16),(44,0,0),0)),(.84,H((0,.05,0),(-5,0,0),3)),(1,{})],alive(2,.5),False)
def roar(u,v):alive(2,.4)(u,v);a=smooth(A_(u),.24,.34)*(1-smooth(A_(u),.72,.84));v['look']=v['look']+A_([1.8*sn(u*84),3.*sn(u*52),2.4*sn(u*47)])*a;v['jaw']=v['jaw']+2.5*a*sn(u*93)
C['display']=(2.9,[(0,{}),(.16,H((0,-.20,.02),(24,0,0),0,hop=(-.01,0) if STAR==3 else (0,0))),(.34,H((0,.36,-.06),(-30,-10,0),48,fly=.35 if STAR>1 else 0,gap=10,twist=6,spin=60)),(.52,H((.12,.38,-.04),(-26,20,6),50,fly=.45 if STAR>1 else 0,gap=12,twist=-6,spin=110)),(.70,H((-.12,.36,-.04),(-24,-18,-6),44,fly=.35 if STAR>1 else 0,gap=10,twist=6,spin=130)),(.86,H((0,-.05,0),(8,0,0),6,fly=0,gap=0,spin=60)),(1,{})],roar,False)
C['taunt']=(2.0,[(0,{}),(.20,H((0,.08,-.24),(-8,0,0),12)),(.36,H((0,-.14,.34),(6,-10,10),48,tip=(4,0,0),twist=8)),(.68,H((0,-.14,.36),(6,12,-10),44,tip=(4,0,0),twist=-8)),(1,{})],roar,False)
C['watch']=(3.6,[(0,{}),(.20,H((-.20,.06,.02),(2,-46,8),3)),(.40,H((-.22,.10,.02),(-4,-50,-5),6)),(.62,H((.20,.06,.02),(2,46,-8),3)),(.80,H((.22,.10,.02),(-4,50,5),6)),(1,{})],alive(2),False)
HD=J['head'];gy={1:.20,2:.26,3:.34}[STAR];gz={1:.86,2:1.06,3:1.12}[STAR];gx={1:.10,2:.16,3:-.30}[STAR];down=(A_([gx,gy,gz])-HD)/F      # where its head comes to lie
def dying(u,v):alive(1,.3*(1-smooth(A_(u),.4,.6)))(u,v);a=smooth(A_(u),.06,.14)*(1-smooth(A_(u),.30,.42));v['look']=v['look']+A_([2*sn(u*110),4*sn(u*90),3*sn(u*97)])*a;v['twist']=v['twist']*(1-smooth(A_(u),.3,.5));v['hop'][0]*=1-smooth(A_(u),.3,.5)
C['death']=(2.1,[(0,{}),(.14,H((.04,.22,-.10),(-34,12,10),46,gap=6,fall=0,twist=8)),(.30,H((-.04,.18,-.12),(-24,-14,-12),36,gap=9,fall=.06,lie=0,twist=-8)),(.52,H(down*.62+A_([0,.12,0]),(34,8,10),22,gap=30,fall=.62,lie=.55)),(.64,H(down,(6,14,16),24,gap=46,fall=.86,lie=.96)),(.72,H(down+A_([0,.05,0]),(0,14,18),14,gap=43,fall=.94,lie=1.)),(.80,H(down,(8,16,20),20,gap=46,fall=1.,lie=1.)),(1,H(down,(9,17,21),22,gap=46,fall=1.,lie=1.))],dying,False)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    if len(sys.argv)<3:
        for h in ((0,0,0),(-.1,.12,-.30)):k=SN.rope(A_(h)*F)[3];print('spare',round(k[-1]-SN.L,2),end=' ')
        print()
    def one(n):T,k,e,l=C[n];T_[0]=T;return n,Mv.clip(T,k,e,l)
    todo=sys.argv[2].split(',') if len(sys.argv)>2 else list(C)
    with ProcessPoolExecutor(2,mp_context=mp.get_context('fork')) as ex:R=dict(ex.map(one,todo))
    for n,c in R.items():
        lo=min((X[b][1]-r_*.75,b) for G,X in c['frames'] for b in SN.names)
        if lo[0]<-.02:print(n,'low',round(lo[0],3),lo[1])
    write(tag,C,R,J,slide=[b for b in P.B if P.UP[b]=='root' and b!='hips'])
