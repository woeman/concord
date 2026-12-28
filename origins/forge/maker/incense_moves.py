# How the Incense Serpents move: what they wind round is lifted on their wings when they travel, and each strikes in its turn. python incense_moves.py STAR [clip,clip]
import sys,os,json,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from serpent import *
STAR=int(sys.argv[1]);tag=f'in{STAR}';I=json.load(open(tag+'.json'));Bn=json.load(open(tag+'-bones.json'));WHO=pickle.load(open(tag+'-who.pkl','rb'));N=len(WHO)
class P_:pass
P=P_();P.B=Bn['order'];P.UP=Bn['up'];P.J={k:np.array(v) for k,v in I['joints'].items()};J=P.J
sn,cs,tau=np.sin,np.cos,2*np.pi;about=lambda a,d:Rt.from_rotvec(n_(a)*np.radians(d)).as_matrix();ry=lambda d:about([0,1.,0],d)
class Grove(Mover):
    """lift (x, y, z)  tip (nod, turn, lean) of all they stand on.  For each serpent, by its number: c how far each length of coil has slid round (degrees)
    a b d  its neck at the root, middle and top; h its head; own 1 if it nods its own way, 0 if toward the enemy; j jaw; w wings (up, back)      fire 180 puts it out"""
    def __init__(s):
        s.P=P;s.J=J;s.UP=P.UP;s.chains=[];s.stand=dict(lift=(0,0,0),tip=(0,0,0),fire=(0,),blow=(0,0))
        for i,w in enumerate(WHO):s.stand.update({f'c{i}':(0,)*len(w['coil']),f'a{i}':(0,0,0),f'b{i}':(0,0,0),f'd{i}':(0,0,0),f'h{i}':(0,0,0),f'own{i}':(1,),f'j{i}':(0,),f'w{i}':(0,0),f'v{i}':(0,)})
    def solve(s,v):
        H=eu(v['tip']);G={'root':np.eye(3),'hips':H};X={'root':np.zeros(3),'hips':np.array(v['lift'],float)};at=lambda n:X[s.UP[n]]+G[s.UP[n]]@(J[n]-J[s.UP[n]])
        for i,w in enumerate(WHO):
            for k,b in enumerate(w['coil']):X[b]=at(b);G[b]=H@about(w['turn'][k],v[f'c{i}'][k])
            Q=PchipInterpolator([0,.25,.62,1.],np.array([[0,0,0],v[f'a{i}'],v[f'b{i}'],v[f'd{i}']]));n=len(w['neck']);R0=H.T@G[w['coil'][-1]];y=ry(w['look']*float(v[f'own{i}'][0]))
            for k,b in enumerate(w['neck'][:-1]):f=(k+1)/n;X[b]=at(b);G[b]=H@y@eu(Q(f))@y.T@part(R0,max(0,1-f*1.4))
            b=w['neck'][-1];X[b]=at(b);G[b]=H@y@eu(v[f'h{i}'])@y.T;p=w['pre'];X[p+'jaw']=at(p+'jaw');G[p+'jaw']=G[b]@w['Rh']@about([1,0,0],float(v[f'j{i}'][0]))@w['Rh'].T
            z=ry(w['look']*.25);up,bk=v[f'w{i}']
            for m,k in ((1,'L'),(-1,'R')):
                a,c=p+f'wing_{k}1',p+f'wing_{k}2';X[a]=at(a);G[a]=G[w['wp']]@z@about([0,1.,0],m*bk)@about([0,0,1.],m*up)@z.T;X[c]=at(c);G[c]=G[a]@z@about([0,0,1.],m*float(v[f'v{i}'][0]))@z.T
        if STAR==3:
            X['fire']=at('fire');G['fire']=H@about([1,0,0],float(v['fire'][0]));a,q=v['blow']
            for k in (1,2,3):b=f'smoke_{k}';X[b]=at(b);G[b]=G[s.UP[b]]@eu((a*sn(q-k*1.1),0,a*cs(q-k*1.1)))
        return G,X
Mv=Grove();PH=[(i*2.39996)%tau for i in range(N)]
def merge(*ks):return sorted([k for q in ks for k in q],key=lambda k:k[0])
Z=lambda i:{f'{c}{i}':(0,0,0) for c in 'abdh'}|{f'own{i}':(1,),f'j{i}':(0,),f'w{i}':(0,0)}
def pose(i,a=None,b=None,d=None,h=None,own=None,j=None,w=None):return {f'{k}{i}':q if isinstance(q,tuple) else (q,) for k,q in dict(a=a,b=b,d=d,h=h,own=own,j=j,w=w).items() if q is not None}
def every(f):o={};[o.update(f(i)) for i in range(N)];return o
# ---- always: they slide a little in their coils, weave, and fan their wings; now and then the wings blur
def alive(n=1,k=1.,beat=2,flutter=()):
    def f(u,v):
        for i in range(N):
            p=PH[i];nc=len(WHO[i]['coil']);v[f'c{i}']=v[f'c{i}']+k*np.array([(3.+3.5*j/nc)*sn(tau*n*u+p-j*.7) for j in range(nc)])-k*np.array([(3.+3.5*j/nc)*sn(p-j*.7) for j in range(nc)])*0
            z=lambda q,m=n:sn(tau*m*u+p+q);v[f'a{i}']=v[f'a{i}']+k*np.array([2*z(0),0,4*z(.5)]);v[f'b{i}']=v[f'b{i}']+k*np.array([3*z(-.6),5*z(.2),5*z(-.4)]);v[f'd{i}']=v[f'd{i}']+k*np.array([3*z(-1.2),6*z(-.6),-4*z(-.4)]);v[f'h{i}']=v[f'h{i}']+k*np.array([2.5*z(-1.6),6*z(-1.2),-2*z(0)])
            a=7*k*sn(tau*beat*n*u+p);fl=0
            for t0,t1 in flutter:t=(u+p/tau*.55)%1;fl+=smooth(np.array(t),t0,t0+.03)*(1-smooth(np.array(t),t1-.03,t1))
            a+=fl*17*sn(tau*round(36*n)*u);v[f'w{i}']=v[f'w{i}']+np.array([a,4*k*sn(tau*beat*n*u+p+1)]);v[f'v{i}']=v[f'v{i}']+np.array([.55*(7*k*sn(tau*beat*n*u+p-.9)+fl*17*sn(tau*round(36*n)*u-1.))]);v[f'j{i}']=v[f'j{i}']+1.5*k*(1+z(1.))
        v['blow']=np.array([5.,tau*2*n*u])
    return f
def fly(beats,much,k=1.):      # wings in earnest
    g=alive(1,k,1)
    def f(u,v):
        g(u,v);m=float(much(u)) if callable(much) else much
        for i in range(N):q=PH[i]*.35;v[f'w{i}']=v[f'w{i}']+np.array([(4+34*sn(tau*beats*u+q))*m,(-6+8*cs(tau*beats*u+q))*m]);v[f'v{i}']=v[f'v{i}']+np.array([22*sn(tau*beats*u+q-1.0)*m])
    return f
def walk(u,v):
    fly(4,1.,.8)(u,v);v['lift']=np.array([.03*sn(tau*u),.16+.030*cs(tau*4*u),0.]);v['tip']=np.array([7+1.5*sn(tau*2*u),0,3.*sn(tau*u)])
    for i in range(N):v[f'a{i}']=v[f'a{i}']+[6,0,0];v[f'b{i}']=v[f'b{i}']+[10,0,0];v[f'd{i}']=v[f'd{i}']+[8,0,0];v[f'h{i}']=v[f'h{i}']+[-2,0,0]
# ---- one of them draws back, and spits
def spit(i,t,k=1.,s=0,long=1.):
    b,f=.20*long,.055*long;return [(max(0,t-b*1.9),Z(i)),(t-b*.62,pose(i,(-8,0,4*s),(-20*k,10*s,8*s),(-27*k,14*s,4*s),(8,8*s,5*s),.4,6,(16,-8))),(t-f*1.5,pose(i,(-9,0,4*s),(-23*k,8*s,8*s),(-32*k,10*s,4*s),(-6,4*s,4*s),.1,34,(20,-10))),
      (t,pose(i,(27*k,0,-3*s),(56*k,-3*s,-4*s),(60*k,-3*s,0),(6,0,-4*s),0.,50,(-20,14))),(t+f*1.6,pose(i,(28*k,0,-3*s),(58*k,-4*s,-4*s),(62*k,-4*s,0),(14,0,-5*s),0.,30,(-12,10))),(min(.97,t+.24*long),pose(i,(5,0,0),(9,0,0),(9,0,0),(4,0,0),.7,4,(0,0))),(min(1.,t+.44*long),Z(i))]
def watchers(but,t):return [(0,{k:q for i in range(N) if i not in but for k,q in Z(i).items()}),(t,{k:q for i in range(N) if i not in but for k,q in pose(i,(3,0,0),(5,0,0),(4,0,0),(3,0,0),.6,8,(9,0)).items()}),(1,{k:q for i in range(N) if i not in but for k,q in Z(i).items()})]
END=[(0,{}),(1,{})];lean=lambda t,a:[(0,dict(tip=(0,0,0))),(t-.18,dict(tip=(-a*.5,0,0))),(t,dict(tip=(a,0,0))),(1,dict(tip=(0,0,0)))]
C={};small=alive(1,.5,2);T=.47
C['idle']=(5.4,END,alive(1,1.,3,((.30,.42),(.78,.84))),True)
C['walk']=(1.15,END,walk,True)
if N==1:one=[[(0,1.,0)],[(0,1.,1)],[(0,1.05,-1)],[(0,1.25,0)]]
elif N==3:one=[[(0,1.,0)],[(1,1.,-1)],[(2,1.,1)],[(0,1.1,0),(1,1.,-1),(2,1.05,1)]]
else:one=[[(0,1.,0)],[(1,1.,-1),(5,1.,1)],[(4,1.,1),(2,1.,-1)],[(0,1.1,0),(1,1.,-1),(4,1.,1),(3,1.,0),(6,1.,0)]]
for k,l in enumerate(one):
    n='attack'+('' if k==0 else str(k+1));D=1.1 if k<3 else 1.25;t0=.47 if k<3 else .50;C[n]=(D,merge(*[spit(i,t0+(.012*q if k==3 else .02*q),a,s) for q,(i,a,s) in enumerate(l)],watchers([i for i,_,_ in l],t0),lean(t0,3 if k<3 else 6)),small,False)
# Guard the Grove: every wing goes up, every neck draws back, and they spit together
def grow(u,v):
    fly(14,lambda u:smooth(np.array(u),.10,.22)*(1-smooth(np.array(u),.40,.50))*.45,.4)(u,v)
C['cast']=(1.75,merge(*[spit(i,.475+.006*(i%3),1.05,0,1.5) for i in range(N)],[(0,dict(lift=(0,0,0),tip=(0,0,0))),(.30,dict(lift=(0,.10,-.03),tip=(-7,0,0))),(.42,dict(lift=(0,.12,-.04),tip=(-8,0,0))),(.49,dict(lift=(0,.02,.05),tip=(9,0,0))),(.58,dict(lift=(0,0,.03),tip=(5,0,0))),(.85,dict(lift=(0,0,0),tip=(0,0,0)))]),grow,False)
def flinch(s,x):return every(lambda i:pose(i,(-7*s,-6*x,5*x),(-15*s,-14*x,9*x),(-16*s,-20*x,8*x),(-10*s,-18*x,9*x),.6,26 if s>0 else 6,(24,-14)))
back=every(Z)
C['hit']=(.5,[(0,back|dict(tip=(0,0,0))),(.22,flinch(1,1)|dict(tip=(-6,0,3))),(.58,every(lambda i:pose(i,(-2,0,0),(-4,-3,2),(-4,-4,2),(-2,-4,2),.9,8,(8,-4)))|dict(tip=(1.5,0,-1))),(1,back|dict(tip=(0,0,0)))],small,False)
C['hit2']=(.55,[(0,back|dict(tip=(0,0,0))),(.24,flinch(-1,-1)|dict(tip=(5,0,-5))),(.58,every(lambda i:pose(i,(2,0,0),(5,3,-2),(5,4,-2),(4,3,-2),.9,6,(6,-3)))|dict(tip=(-1,0,1.5))),(1,back|dict(tip=(0,0,0)))],small,False)
bow=lambda k:every(lambda i:pose(i,(12*k,0,0),(26*k,0,0),(38*k,0,0),(42*k,0,0),1.,0,(-26*k,40*k)))
C['salute']=(2.4,[(0,back),(.30,bow(1)),(.60,bow(1.03)),(.84,every(lambda i:pose(i,(-3,0,0),(-5,0,0),(-5,0,0),(-4,0,0),1.,0,(12,-4)))),(1,back)],alive(1,.4,2),False)
hi=lambda j,x:every(lambda i:pose(i,(-7,0,0),(-12,4*x,3*x),(-18,6*x,4*x),(-12,8*x,4*x),1.,j,(24,-10)))
C['display']=(2.9,[(0,back|dict(lift=(0,0,0))),(.16,bow(.4)|dict(lift=(0,0,0))),(.36,hi(44,1)|dict(lift=(0,.14,0))),(.54,hi(48,-1)|dict(lift=(0,.16,0))),(.70,hi(40,1)|dict(lift=(0,.14,0))),(.88,bow(.12)|dict(lift=(0,0,0))),(1,back)],fly(17,lambda u:smooth(np.array(u),.22,.34)*(1-smooth(np.array(u),.70,.84))*.62,.7),False)
C['taunt']=(2.0,[(0,back|dict(tip=(0,0,0))),(.18,flinch(.5,0)|dict(tip=(-4,0,0))),(.36,every(lambda i:pose(i,(12,0,0),(20,0,0),(16,-6,0),(-2,-8,0),.2,46,(26,-12)))|dict(tip=(6,0,0))),(.70,every(lambda i:pose(i,(12,0,0),(20,0,0),(16,6,0),(-2,8,0),.2,44,(26,-12)))|dict(tip=(6,0,0))),(1,back|dict(tip=(0,0,0)))],fly(12,lambda u:smooth(np.array(u),.25,.36)*(1-smooth(np.array(u),.68,.8))*.3,.6),False)
look=lambda x:every(lambda i:pose(i,(0,8*x,0),(0,22*x,-3*x),(-2,34*x,-2*x),(0,46*x,-3*x),1.,2,(4,0)))
C['watch']=(3.6,[(0,back),(.20,look(-1)),(.42,look(-1.04)),(.62,look(1)),(.82,look(1.04)),(1,back)],alive(1,.7,3,((.45,.55),)),False)
# ---- the end: the wings close, the necks go slack one after another. A twig falls; a tree and an altar are left standing, and the fire goes out
droop=[(0,back)]
for i in range(N):
    q=.05*((i*3)%N)/max(1,N-1);s=1 if i%2 else -1;dr={1:(20,46,60),2:(52,112,142),3:(56,118,146)}[STAR];droop+=[(.13+q,pose(i,(-10,0,4*s),(-20,6*s,8*s),(-28,8*s,6*s),(-26,8*s,8*s),1.,44,(34,-16))),(.28+q,pose(i,(-6,0,-3*s),(-12,-6*s,-6*s),(-14,-8*s,-4*s),(-10,-8*s,-8*s),1.,34,(8,10))),(.56+q,pose(i,(dr[0],4*s,0),(dr[1],8*s,0),(dr[2],10*s,0),(dr[2]*.9,12*s,6*s),1.,20,(-44,48))),(.66+q,pose(i,(dr[0]-5,4*s,0),(dr[1]-9,8*s,0),(dr[2]-10,10*s,0),(dr[2]*.8,12*s,8*s),1.,12,(-38,52))),(1,pose(i,(dr[0],4*s,0),(dr[1],8*s,0),(dr[2],10*s,0),(dr[2]*.92,13*s,9*s),1.,18,(-46,56)))]
down={1:[(0,dict(tip=(0,0,0),lift=(0,0,0))),(.30,dict(tip=(-4,0,-6),lift=(0,0,0))),(.62,dict(tip=(14,8,80),lift=(-.10,.13,0))),(.70,dict(tip=(12,8,74),lift=(-.10,.15,0))),(.80,dict(tip=(14,8,81),lift=(-.10,.13,0))),(1,dict(tip=(14,8,81),lift=(-.10,.13,0)))],2:[(0,dict(tip=(0,0,0))),(.30,dict(tip=(-3,0,0))),(.62,dict(tip=(4,0,-3))),(.75,dict(tip=(2.5,0,-2))),(1,dict(tip=(3,0,-2.5)))],3:[(0,dict(fire=(0,))),(.50,dict(fire=(0,))),(.60,dict(fire=(180,))),(1,dict(fire=(180,)))]}[STAR]
C['death']=(2.0,merge(droop,down),lambda u,v:fly(16,lambda u:smooth(np.array(u),.08,.14)*(1-smooth(np.array(u),.28,.42))*.5,.0)(u,v),False)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    from move import write
    def one_(n):T,k,e,l=C[n];return n,Mv.clip(T,k,e,l)
    todo=sys.argv[2].split(',') if len(sys.argv)>2 else list(C)
    with ProcessPoolExecutor(2,mp_context=mp.get_context('fork')) as ex:R=dict(ex.map(one_,todo))
    for n,c in R.items():      # no head may go through the floor
        low=min((X[w['pre']+'head'][1],w['pre']) for G,X in c['frames'] for w in WHO)
        if low[0]<.07:print(n,'low',low)
    write(tag,C,R,J)
