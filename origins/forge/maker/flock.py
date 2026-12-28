# How a bird from bird.py moves. Wings fold and open joint by joint, great feathers fan from joints of their own and their ends bend behind the
# beat; feet are placed and the legs reach for them; the head keeps its own heading whatever the body does, as a bird's does.
#   hips (x,y,z)   body chest neck head tail (nod, turn, lean)    fan  degrees the tail opens    jaw
#   wL wR  (raise, forward, twist, fold 0..1, bend, flex)          raise lifts, bend carries the lift out to the tip, flex bends the feathers' ends
#   fL fR  foot (out, forward, lift, turn, heel)   hold (left, right): 1 on the ground, 0 riding with the body    curl  the toes close    coil  a long neck drawn into an S
from move import *
DEG=np.radians;tau=2*np.pi;S_=np.sin
ss=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def r2(a):c,s=np.cos(DEG(a)),np.sin(DEG(a));return np.array([[c,-s,0],[s,c,0],[0,0,1.]])
def rn(a):c,s=np.cos(DEG(a)),np.sin(DEG(a));return np.array([[c,0,-s],[0,1,0],[s,0,c]])
def rx(a):return Rt.from_rotvec([DEG(a),0,0]).as_matrix()
class Fowl(Mover):
    BASE=dict(hips=(0,0,0),body=(0,0,0),chest=(0,0,0),neck=(0,0,0),coil=(0,),head=(0,0,0),jaw=(0,),tail=(0,0,0),fan=(0,),wL=(0,0,0,0,0,0),wR=(0,0,0,0,0,0),fL=(0,0,0,0,0),fR=(0,0,0,0,0),hold=(1,1),curl=(0,),aux=(0,0,0,0))
    FOLDED=dict(arm=(-80,102,-94),fan=(-99,-97,-95,-93,-91))
    def __init__(s,P,S,stand={},flank=(74,-16,12),extra=None,folded=None):
        """S: the spec the bird was built from. flank: how a folded wing lies on his side (turned back, tipped, twisted, and if given: swung toward the tail, then how far it slides out and up as it closes)"""
        s.P=P;s.J=J=P.J;s.UP=P.UP;s.chains=[];s.stand={**s.BASE,**stand};s.kids=list(P.B);s.extra=extra;w=S['wing'];s.flank=flank;s.FOLDED=folded or s.FOLDED;s.stiff=S['leg'].get('stiff',0)      # stiff: legs that never bend at the ankle (towers)
        import bird as bd
        s.F={};s.lay=bd.wingplan(w)
        for q,m in (('L',1),('R',-1)):u=n_(np.array(w['out'],float));v=np.array(w['up'],float);v=n_(v-u*(v@u));s.F[q]=np.stack([u,v,np.cross(v,u)],1)*np.array([m,1,1])[:,None]
        a=lambda p:np.degrees(np.arctan2(p[1],p[0]));L=s.lay;s.open=(a(L['E']),a(L['W']-L['E']),a(L['T']-L['W']));s.fans=L['angs'];s.NK=[b for b in P.B if b[:4]=='neck']
    def solve(s,v):
        J=s.J;G={'root':np.eye(3)};X={'root':np.zeros(3)};at=lambda n:X[s.UP[n]]+G[s.UP[n]]@(J[n]-J[s.UP[n]])
        def put(n,R):X[n]=at(n);G[n]=R
        H=eu(v['body']);G['hips']=H;X['hips']=J['hips']+v['hips'];C=H@eu(v['chest']);put('spine',between(H,C,.5));put('chest',C);hd=eu(v['head']);k=len(s.NK);co=float(v['coil'][0]);nk=eu(v['neck'])
        for i,n in enumerate(s.NK):t=(i+1)/k;put(n,between(C@part(nk,t),hd,.35*t*t)@rx(co*np.sin(t*tau*.92)))
        put('head',hd);put('jaw',hd@rx(float(v['jaw'][0])))
        T=H@eu(v['tail']);put('tail_1',T);put('tail_2',T@rx(-.45*float(v['tail'][0])*0+float(v['aux'][3])));ax=n_(np.cross(s.td,[1.,0,0]));f=float(v['fan'][0])
        for q,m in (('L',1),('R',-1)):put(f'tail_{q}',T@Rt.from_rotvec(ax*DEG(-f)*m).as_matrix())
        for q,m in (('L',1),('R',-1)):
            ra,sw,tw,fo,be,fl=[float(x) for x in v['w'+q]];F=s.F[q];mz=lambda a:Rt.from_rotvec([0,0,DEG(a)*m]).as_matrix();my=lambda a:Rt.from_rotvec([0,-DEG(a)*m,0]).as_matrix();mu=lambda a:Rt.from_rotvec(F[:,0]*m*DEG(a)*m).as_matrix()
            O=mz(ra)@my(sw)@mu(tw);a,b,c,sw_,out_,rise=(*s.flank,0,0,0)[:6];Z=mz(ra)@my(sw)@(mz(b)@my(-a)@mu(c+tw));R=C@between(O,Z,ss(fo,0,1));L=lambda M:R@F@M@F.T;up=0.
            for i in range(3):d=(s.FOLDED['arm'][i]+sw_-s.open[i])*fo;up=be*(0,.40,1.)[i];put(f'wing_{q}_{i+1}',L(rn(up)@r2(d)));X[f'wing_{q}_{i+1}']=X[f'wing_{q}_{i+1}']+(C@np.array([m*out_,rise,0])*ss(fo,0,1) if i==0 else 0)
            for i in range(5):
                a0=s.fans[i];d=(s.FOLDED['fan'][i]+sw_-a0)*fo;ph=a0+d;up=be*(.40 if i<2 else 1.);put(f'fan_{q}_{i+1}',L(rn(up)@r2(d)));put(f'flex_{q}_{i+1}',L(rn(up)@r2(ph)@rn(fl*(.7+.12*i))@r2(-ph)@r2(d)))
            # legs
            hp,kn,an,ft=[J[f'leg_{q}_{i}'] for i in (1,2,3,4)];f_=v['f'+q];h=float(np.ravel(v['hold'])[0 if q=='L' else 1]);yaw=Rt.from_rotvec([0,DEG(f_[3])*m,0]).as_matrix();off=np.array([f_[0]*m,f_[2],f_[1]]);to=(ft+off)*h+(X['hips']+H@(ft+off-J['hips']))*(1-h);base=between(H,np.eye(3),h)@yaw;A=X['hips']+H@(hp-J['hips']);heel=f_[4]
            u0,f0=kn-hp,an-kn;Rs=base@rx(heel);W=to+Rs@(an-ft)-A;l=np.linalg.norm(W);foot_=A+W;la,lb=np.linalg.norm(u0),np.linalg.norm(f0)
            for _ in range(0 if s.stiff else 6):      # the shank leans until the leg can reach
                Rs=base@rx(heel);W=to+Rs@(an-ft)-A;l=np.linalg.norm(W)
                if l<=(la+lb)*.985:break
                heel+=min(22,(l-(la+lb)*.98)*200)
            r=np.clip(l,abs(la-lb)+.02,(la+lb)*.995);n=n_(W);W=n*r;n0=n_(an-hp);q0=n_(u0-n0*(u0@n0));qw=H@np.array([m*.22,.15,1.]);qv=n_(qw-n*(qw@n));x=(r*r+la*la-lb*lb)/(2*r);y=np.sqrt(max(0,la*la-x*x));e=n*x+qv*y;h0,h1=np.cross(q0,n0),np.cross(qv,n);X[f'leg_{q}_1']=A;G[f'leg_{q}_1']=carry(u0,h0,e,h1);X[f'leg_{q}_2']=A+e;G[f'leg_{q}_2']=carry(f0,h0,W-e,h1);X[f'leg_{q}_3']=foot_ if s.stiff else A+W;G[f'leg_{q}_3']=Rs;X[f'leg_{q}_4']=(foot_ if s.stiff else A+W)+Rs@(ft-an);cu=float(v['curl'][0]);foot=between(base,Rs,np.clip((f_[4]-14)/40,0,.85) if h>.5 else .8);G[f'leg_{q}_4']=foot;put(f'toes_{q}',foot@rx(cu));put(f'hal_{q}',foot@rx(-cu*1.1))
        if s.extra:s.extra(s,v,G,X,put)
        for n in s.kids:
            if n not in G:put(n,G[s.UP[n]])
        return G,X
    def pose(s,**k):return {q:tuple(np.array(s.stand[q],float)+np.array(w,float)) for q,w in k.items()}      # what is added to how he stands
def flock(tag,S,stand,**k):
    P=figure(tag);M=Fowl(P,S,stand,**k);d=n_(np.array(S['tail']['dir'],float));M.td=d;return M
def flap(v,ph,amp=30,lift=.03,sides='LR',fold=.10):      # one whole beat as ph goes from 0 to 1: down first
    w=tau*ph;c,s_=np.cos(w),S_(w)
    for q in sides:v['w'+q]=v['w'+q]+np.array([amp*c,amp*.22*s_,-amp*.20*s_,fold*max(0,-S_(w-.3)),amp*.50*S_(w-.35),amp*.55*S_(w-.8)])
    v['hips']=v['hips']+[0,-lift*np.cos(w-.7),0]
def add(v,**k):
    for q,w in k.items():v[q]=v[q]+np.asarray(w,float)
def both(*F):
    def f(u,v):
        for g in F:g(u,v)
    return f
def glance(L):      # quick turns of the head with stillness between, the way a bird looks: (when, nod, turn, lean)
    t=[q[0] for q in L];y=np.array([q[1:] for q in L],float)
    def f(u,v):
        i=max(0,int(np.searchsorted(t,u,'right'))-1);a=y[i-1] if i else y[-1];k=ss(u,t[i],t[i]+.045);v['head']=v['head']+a*(1-k)+y[i]*k
    return f
def breathe(n=2,a=1.):
    def f(u,v):w=S_(tau*u*n);z=S_(tau*u*n-.7);add(v,hips=(0,.006*a*w,0),chest=(-1.1*a*w,0,0),wL=(1.4*a*z,0,0,0,1.2*a*z,2*a*z),wR=(1.4*a*z,0,0,0,1.2*a*z,2*a*z),tail=(1.5*a*z,0,0))
    return f
def stride(st=.34,lift=.13,duty=.6,sway=1.,heel=46):      # the walk: head held still in the air while the body goes on under it, then thrown forward
    def f(u,v):
        for q,p in (('L',0.),('R',.5)):
            x=(u-p)%1
            if x<duty:k=x/duty;add(v,**{'f'+q:(0,st*(.5-k),0,0,heel*.55*ss(k,.62,1.))})
            else:k=(x-duty)/(1-duty);e=k*k*(3-2*k);z=S_(np.pi*k);add(v,**{'f'+q:(0,st*(e-.5),lift*z,0,heel*(.55*(1-ss(k,0,.5))+.55*z))});v['curl']=v['curl']+38*z*.5
        w=tau*u;add(v,hips=(.018*sway*S_(w),.012*np.cos(2*w+2.4)-.012,0),body=(4+1.5*S_(2*w),2*sway*S_(w),2.4*sway*S_(w)),chest=(0,-2*sway*S_(w),-1.5*sway*S_(w)),neck=(7*S_(2*w+.4),0,0),head=(1.5*S_(2*w+1),0,0),tail=(3*S_(2*w-.6),-5*sway*S_(w-.5),0),wL=(2.5*S_(2*w-.5),0,0,0,2*S_(2*w-1),3*S_(2*w-1.3)),wR=(2.5*S_(2*w-.5),0,0,0,2*S_(2*w-1),3*S_(2*w-1.3)))
    return f
