# How Sheri and Hurri move: python pair_moves.py STAR [clip,clip]   Two bulls of cattle_moves.py, the second a mirror of the first, with the yoke, the storm and the wheel carried between them
import sys,os,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from cattle_moves import *
STAR=int(sys.argv[1]);tag=f's{STAR}';I=json.load(open(tag+'.json'));Bn=json.load(open(tag+'-bones.json'));JJ={k:np.array(v) for k,v in I['joints'].items()};UP=Bn['up'];GAP=Bn['gap'];YK=np.array(Bn['yoke'])
def one(pre,x):
    class P_:pass
    P=P_();P.B=[b[len(pre):] if b!='root' else b for b in Bn['order'] if b=='root' or (b.startswith('b_') if pre else not b.startswith(('b_','yoke','cloud','wheel','bolt')))];P.UP={b:(UP[pre+b][len(pre):] if UP[pre+b] and UP[pre+b]!='root' else UP[pre+b]) if b!='root' else None for b in P.B};P.J={b:JJ[pre+b if b!='root' else b]-[x*(b!='root'),0,0] for b in P.B};return mover(P,Bn['tip'],Bn['muzzle'])
def mirrored(C):
    sw=dict(FR='FL',FL='FR',HR='HL',HL='HR')
    def key(k):
        o={}
        for n,v in k.items():
            if n in ('turn','spine','head'):v=(v[0],-v[1],-v[2])
            elif n=='hips':v=(-v[0],v[1],v[2])
            o[sw.get(n,n)]=v
        return o
    def ex(f):
        if f is None:return None
        def g(u,v):
            w=key(v);w={k:np.array(q,float) for k,q in w.items()};f(u,w);m=key(w)
            for k in m:v[k]=np.array(m[k],float)
        return g
    return {n:(T,[(t,key(k)) for t,k in K],ex(e),l) for n,(T,K,e,l) in C.items()}
C=clips()
# Storm Chariot: back on their haunches, then six driving strides and the whole weight of both of them. The blow lands at 1.05 seconds
run_=lambda t,z,a,b,h:(t,dict(hips=(0,-.05+.03*h,z),turn=(-5*h,0,0),spine=(3*h,0,0),head=(20-6*h,0,0),jaw=(8,),**{a:(.02,.34+z,.20,34),b:(.02,z-.16,.03,34),'H'+a[1]:(.02,z-.20,.04,24),'H'+b[1]:(.02,z+.20,.12,16)}))
C['cast']=(1.75,[(0,{}),(.12,dict(hips=(0,-.12,-.24),turn=(5,0,0),spine=(7,0,0),head=(24,0,0))),(.21,dict(hips=(0,-.03,-.20),turn=(-24,0,0),spine=(-7,0,0),head=(-12,0,0),jaw=(18,),FR=(.0,.12,.50,60),FL=(.0,.02,.42,66))),run_(.30,.02,'FR','FL',1),run_(.37,.12,'FL','FR',-1),run_(.44,.22,'FR','FL',1),run_(.51,.32,'FL','FR',-1),run_(.56,.38,'FR','FL',1),
    (.60,dict(hips=(0,-.13,.52),turn=(5,0,0),spine=(8,0,0),head=(30,0,0),jaw=(4,),FR=(.04,.54,0,0),FL=(.04,.44,0,0),HR=(.02,.28,0,12),HL=(.02,.22,0,14))),(.67,dict(hips=(0,-.10,.46),turn=(2,0,0),spine=(2,0,0),head=(6,0,0),jaw=(10,),FR=(.04,.54,0,0),FL=(.04,.44,0,0),HR=(.02,.28,0,4),HL=(.02,.22,0,4))),(.75,dict(hips=(0,-.05,.38),turn=(-4,0,0),spine=(-7,0,0),head=(-26,0,0),jaw=(20,),FR=(.04,.46,0,0),FL=(.04,.40,0,0),HR=(.02,.28,0,0),HL=(.02,.22,0,0))),
    (.87,dict(hips=(0,-.04,.16),head=(-4,0,0),jaw=(6,),FR=(.02,.20,.06,16),FL=(.02,.26,0,0),HR=(.02,.10,.05,8),HL=(.02,.16,0,0))),(1,{})],None,False)
if __name__=='__main__':
    names=sys.argv[2].split(',') if len(sys.argv)>2 else list(C)
    if STAR==1:write(tag,C,run(one('',0.),C,names),JJ);sys.exit()
    D=mirrored(C)
    for n in ('attack3','cast','taunt','hit'):      # they are not a reflection: one is a touch behind the other
        T,K,e,l=D[n];D[n]=(T,[(t if t in (0,1) else min(.985,t+.012*(1 if n!='cast' else np.sin(t*30))),k) for t,k in K],e,l)
    A=run(one('',-GAP),C,names);B=run(one('b_',GAP),D,names);R={};wax=n_(np.array([.22,.10,1.]))
    rng=np.random.default_rng(4)
    for n in names:
        T,_,_,loop=C[n];fa=A[n]['frames'];fb=B[n]['frames'];N=len(fa)
        if loop:k=int(N*(.37 if n=='idle' else .16));fb=fb[k:-1]+fb[:k+1]
        out=[]
        flick=[rng.random(3)*6.28 for _ in range(3)]
        for i in range(N):
            u=i/(N-1);G={'root':np.eye(3)};X={'root':np.zeros(3)}
            for pre,x,(g,p) in (('',-GAP,fa[i]),('b_',GAP,fb[i])):
                for b in g:
                    if b!='root':G[pre+b]=g[b];X[pre+b]=p[b]+[x,0,0]
            at=lambda pre,x:X[pre+'neck']+G[pre+'neck']@(YK+[x,0,0]-JJ[pre+'neck']);pa,pb=at('',-GAP),at('b_',GAP);w=n_(pb-pa);y=n_(G['neck'][:,1]+G['b_neck'][:,1]+[0,.02,0]);y=n_(y-w*(y@w));Gy=np.stack([w,y,np.cross(w,y)],1);m=(pa+pb)/2;hp=((X['hips']-JJ['hips'])+(X['b_hips']-JJ['b_hips']))/2;fall=smooth_(u,.46,.70) if n=='death' else 0.
            if fall>0:Gy=between(Gy,rx(82),fall);m=m*(1-fall)+np.array([.03,.80,.30])*fall+np.array([0,.25*np.sin(np.pi*fall),0])
            G['yoke']=Gy;X['yoke']=m
            if STAR==3:
                bob=lambda k:np.array([.012*S_(tau*u*(1 if loop else 0)+k*2.1),.022*S_(tau*u*(2 if n=='idle' else 1)+k*1.7),0]);sink=np.array([0,-2.5*smooth_(u,.50,.92) if n=='death' else 0,0]);push=np.array([0,hp[1]*.4,hp[2]*.85]) if n!='death' else np.zeros(3)
                for k in range(3):b=f'cloud_{k+1}';G[b]=Rt.from_euler('z',2.2*S_(tau*u+k*2),degrees=True).as_matrix();X[b]=JJ[b]+bob(k)+push+sink
                turns=2 if n in ('cast','walk') else 1;a=tau*turns*(u if loop else u*u*(3-2*u));G['wheel']=Rt.from_rotvec(wax*a).as_matrix();X['wheel']=JJ['wheel']+bob(3)*.6+push+sink*(.0 if n=='death' else 1)
                if n=='death':q=smooth_(u,.52,.74);G['wheel']=G['wheel']@rx(0) if q==0 else between(G['wheel'],rx(-86),q);X['wheel']=JJ['wheel']*(1-q)+np.array([.10,.10,-1.25])*q+[0,.22*np.sin(np.pi*q),0]
                for k in range(3):      # each bolt strikes, holds and is gone
                    b=f'bolt_{k+1}';t=u*T;c=(t/(T/max(1,round(T/.85)))+k/3)%1;on=smooth_(c,.0,.05)*(1-smooth_(c,.52,.60)) if n!='cast' else max(smooth_(u,.14+.03*k,.18+.03*k)*(1-smooth_(u,.80,.86)),0);on=0 if n=='death' and u>.45 else on;turn_=int(t/(T/max(1,round(T/.85)))+k/3)%max(1,round(T/.85))
                    G[b]=Rt.from_euler('YZ',[turn_*137.,8*S_(turn_*3.+k)],degrees=True).as_matrix();X[b]=JJ[b]+push+sink-np.array([0,.95,0])*(1-on)
            out.append((G,X))
        rot={}
        for b in Bn['order']:
            p=UP[b];q=Rt.from_matrix(np.array([(G[p].T if p else np.eye(3))@G[b] for G,X in out])).as_quat()
            for i in range(1,N):
                if q[i]@q[i-1]<0:q[i]*=-1
            rot[b]=q
        R[n]=dict(t=A[n]['t'],rot=rot,move=dict(hips=np.array([X['hips'] for G,X in out])),frames=out)
    write(tag,C,R,JJ,slide=['b_hips','yoke']+[b for b in Bn['order'] if b.startswith(('cloud','wheel','bolt'))])
