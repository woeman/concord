# Movement for a figure with a skeleton of its own. A clip is a list of key poses; each names only what it changes. Hands and feet are
# placed and the limbs reach for them, the head looks where it is told whatever the body does, and everything that hangs (cloth, hair,
# crest, tassel) is a chain of springs that follows the body through the clip, kept outside the legs and back.
#   hips  (x, y, z) metres from where they stand     turn, spine, head  degrees (nod forward, turn left, lean left); head is the figure's own way, not the body's
#   R L   wrist from its shoulder, in arm lengths, riding with the chest: (out, up, forward)      Ra La  which way a held shaft points, same frame   Re Le  which way its blade faces
#   Rp Lp where the elbow goes      Rg Lg grip 0 open to 1 fist       fR fL  foot (x, z, lift, turn out, heel up)     grip  how firmly the feet hold the floor (0: they ride with the hips)
import numpy as np
from scipy.spatial.transform import Rotation as Rt
from scipy.interpolate import PchipInterpolator
n_=lambda v:np.asarray(v,float)/(np.linalg.norm(v)+1e-9)
def eu(a):return Rt.from_euler('YXZ',[a[1],a[0],-a[2]],degrees=True).as_matrix()     # nod, turn, lean
def part(R,k):return Rt.from_rotvec(Rt.from_matrix(R).as_rotvec()*k).as_matrix()
def between(A,B,k):return A@part(A.T@B,k)
def frame(a,b):a=n_(a);b=np.asarray(b,float);b=n_(b-a*(a@b));return np.stack([a,b,np.cross(a,b)],1)
def carry(a0,b0,a1,b1):return frame(a1,b1)@frame(a0,b0).T        # the turn that takes one pair of directions to another
def least(a,b):
    a,b=n_(a),n_(b);v=np.cross(a,b);c=a@b
    if c<-.9999:return Rt.from_rotvec(np.pi*n_(np.cross(a,[1,.1,.2]))).as_matrix()
    K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+K+K@K/(1+c)
class Mover:
    BASE=dict(hips=(0,0,0),turn=(0,0,0),spine=(0,0,0),head=(0,0,0),jaw=(0,),R=(.25,-.8,.2),L=(.25,-.8,.2),Rp=(.5,-.5,-1),Lp=(.5,-.5,-1),Ra=(0,.3,1),La=(0,.3,1),Re=(0,0,0),Le=(0,0,0),Rg=(1,),Lg=(1,),fR=(.16,0,0,14,0),fL=(.16,0,0,14,0),grip=(1,),stiff=(1,))
    def __init__(s,P,chains=(),stand={}):
        s.P=P;s.J=J=P.J;s.UP=P.UP;s.chains=list(chains);s.stand={**s.BASE,**stand};s.hand={}
        for S,m in (('R',-1),('L',1)):
            w=J[f'arm_{S}_03'];a,b=J[f'index_{S}_1'],J[f'fist_{S}_1'];f=n_((a+b)/2-w);g=a-b;g=n_(g-f*(g@f));p=J[f'fist_{S}_3']-b;p=n_(p-f*(p@f)-g*(p@g));s.hand[S]=dict(f=f,g=g,p=p,at=w+f*np.linalg.norm((a+b)/2-w)*.92+p*.030)
        s.floor={S:J[f'leg_{S}_03'][1] for S in 'LR'}
        s.kids=[b for b in P.B if b not in {q for c in s.chains for q in c['bones']}]
    def grip(s,S):return s.hand[S]['at']
    def solve(s,v):
        J=s.J;G={'root':np.eye(3)};X={'root':np.zeros(3)};at=lambda n:X[s.UP[n]]+G[s.UP[n]]@(J[n]-J[s.UP[n]])
        def put(n,R):X[n]=at(n);G[n]=R
        G['hips']=eu(v['turn']);X['hips']=J['hips']+v['hips'];sp=eu(v['spine'])
        for n,k in (('spine_01',.3),('spine_02',.6),('spine_03',1.)):put(n,G['hips']@part(sp,k))
        C=G['spine_03'];hd=eu(v['head']);put('neck_01',between(C,hd,.45));put('head',hd);put('jaw',hd@eu((float(v['jaw'][0]),0,0)))
        for S,m in (('R',-1),('L',1)):
            c,a,b,w=[J[f'arm_{S}_{k}'] for k in ('collar','01','02','03')];mir=np.array([m,1,1]);u0,f0=b-a,w-b;la,lb=np.linalg.norm(u0),np.linalg.norm(f0);cn=f'arm_{S}_collar';X[cn]=at(cn)
            t=X[cn]+C@(a-c)+C@(v[S]*mir)*(la+lb);want=n_(C.T@(t-X[cn]));low=n_(np.array([m*.9,-.35,.1]));G[cn]=C@part(least(low,want),.20);sh=X[cn]+G[cn]@(a-c)
            r=t-sh;d=np.clip(np.linalg.norm(r),abs(la-lb)+.03,(la+lb)*.995);n=n_(r);q=C@(v[S+'p']*mir);q=n_(q-n*(q@n));x=(d*d+la*la-lb*lb)/(2*d);y=np.sqrt(max(0,la*la-x*x));e=n*x+q*y;W=n*d
            n0=n_(w-a);q0=n_(u0-n0*(u0@n0));h0=np.cross(q0,n0);h1=np.cross(q,n);Gu=carry(u0,h0,e,h1);Gf=carry(f0,h0,W-e,h1);H=s.hand[S];fd=n_(W-e);sd=n_(C@(v[S+'a']*mir));bl=C@(v[S+'e']*mir)
            fw=fd-sd*(fd@sd);fw=fw*min(1,np.linalg.norm(fw)*2.5)+bl;fw=fw if np.linalg.norm(fw)>.05 else np.cross(sd,[1,0,0]);Gh=carry(H['g'],H['f'],sd,fw);k=1-float(v[S+'g'][0]);Gh=between(Gh,Gf,k*.8)
            tw=Rt.from_matrix(Gf.T@Gh).as_quat();ax=n_(f0);an=2*np.arctan2(tw[:3]@ax,tw[3]);an=(an+np.pi)%(2*np.pi)-np.pi;Gt=Gf@Rt.from_rotvec(ax*an*.55).as_matrix()
            G[f'arm_{S}_01'],G[f'arm_{S}_02'],G[f'arm_{S}_twist'],G[f'arm_{S}_03']=Gu,Gf@Rt.from_rotvec(ax*an*.12).as_matrix(),Gt,Gh;X[f'arm_{S}_01']=sh;X[f'arm_{S}_02']=sh+e;X[f'arm_{S}_twist']=sh+e+Gf@(J[f'arm_{S}_twist']-b);X[f'arm_{S}_03']=sh+W
            axis=np.cross(H['f'],H['p']);g_=float(v[S+'g'][0])
            for nm,am in (('index',(68,74,44)),('fist',(74,78,44)),('thumb',(8,26,38))):
                for i in range(3):
                    bn=f'{nm}_{S}_{i+1}';ax_=axis if nm!='thumb' else n_(np.cross(J[f'thumb_{S}_2']-J[f'thumb_{S}_1'],H['p']*1.-H['f']*.0-H['g']*.6));put(bn,G[s.UP[bn]]@Rt.from_rotvec(ax_*np.radians(am[i]*g_)).as_matrix())
            # legs
            hp,kn,ak=[J[f'leg_{S}_0{i}'] for i in (1,2,3)];ball=J[f'toe_{S}'];F=v['f'+S];yaw=eu((0,F[3]*m,0));y0=s.floor[S];base=np.array([F[0]*m,y0+F[2],F[1]]);pt=np.radians(F[4]);Rf=yaw@Rt.from_rotvec([pt,0,0]).as_matrix()
            piv=(ball-ak)*[1,1,1] if pt>0 else np.array([0,-y0,-.05]);ank=base+yaw@piv-Rf@piv;k=float(v['grip'][0]);ride=X['hips']+G['hips']@(ak-J['hips']);ank=ank*k+ride*(1-k);Rf=between(G['hips'],Rf,k)
            hh=X['hips']+G['hips']@(hp-J['hips']);X[f'leg_{S}_01']=hh;u0,f0=kn-hp,ak-kn;la,lb=np.linalg.norm(u0),np.linalg.norm(f0);r=ank-hh;d=np.clip(np.linalg.norm(r),.12,(la+lb)*.9985);n=n_(r)
            q=n_(Rf@np.array([0,0,1.])*.6+G['hips']@np.array([m*.18,0,1.])*.6+np.array([0,0,1e-3])) if k>.5 else G['hips']@np.array([m*.15,0,1.]);q=n_(q-n*(q@n));x=(d*d+la*la-lb*lb)/(2*d);y=np.sqrt(max(0,la*la-x*x));e=n*x+q*y;W=n*d
            n0=n_(ak-hp);q0=np.array([m*.12,0,1.]);q0=n_(q0-n0*(q0@n0));h0=np.cross(q0,n0);h1=np.cross(q,n);G[f'leg_{S}_01']=carry(u0,h0,e,h1);G[f'leg_{S}_02']=carry(f0,h0,W-e,h1);X[f'leg_{S}_02']=hh+e;X[f'leg_{S}_03']=hh+W;G[f'leg_{S}_03']=Rf
            put(f'toe_{S}',Rf@Rt.from_rotvec([-pt*k*.9,0,0]).as_matrix() if pt>0 else Rf)
        for n in s.kids:
            if n not in G:put(n,G[s.UP[n]])
        return G,X
    # ---- keys to frames
    def table(s,keys,loop=False):
        T=[k[0] for k in keys];o={}
        for c,b in s.stand.items():
            t=[(k[0],np.array(k[1][c],float)) for k in keys if c in k[1]]
            if not t:o[c]=(lambda x:(lambda u:x))(np.array(b,float));continue
            if t[0][0]>0:t.insert(0,(0,np.array(b,float)))
            if t[-1][0]<1:t.append((1,np.array(b,float)))
            a=np.array([q[0] for q in t]);y=np.array([q[1] for q in t]);o[c]=PchipInterpolator(a,y)
        return lambda u:{c:np.array(f(u),float) for c,f in o.items()}
    def clip(s,T,keys,extra=None,loop=False,fps=30):
        f=s.table(keys);n=int(round(T*fps));sub=4;fr=[]
        for i in range(n*sub+1):
            u=i/(n*sub);v=f(u%1 if loop and u<1 else (0 if loop else u))
            if extra:extra(u,v)
            fr.append(s.solve(v))
        s.hang(fr,T/(n*sub),loop);keep=fr[::sub];t=np.linspace(0,T,n+1);rot={};mv={}
        for b in s.P.B:
            p=s.UP[b];q=Rt.from_matrix(np.array([(G[p].T if p else np.eye(3))@G[b] for G,X in keep])).as_quat()
            for i in range(1,len(q)):
                if q[i]@q[i-1]<0:q[i]*=-1
            rot[b]=q
        mv['hips']=np.array([X['hips'] for G,X in keep]);return dict(t=t,rot=rot,move=mv,frames=keep)
    # ---- what hangs: each chain is a dict(bones, tip, k spring, c drag, g weight, r its own thickness, hit [(bone, bone, radius)])
    def hang(s,fr,dt,loop):
        for c in s.chains:
            B=c['bones'];J=s.J;P=[J[b] for b in B]+[np.array(c['tip'],float)];up=s.UP[B[0]];N=len(B);rest=[P[i+1]-P[i] for i in range(N)];L=[np.linalg.norm(r) for r in rest];k,dr,g=c.get('k',90),c.get('c',9),c.get('g',5);p=v=None
            seq=[(0,0)]*0;n=len(fr);order=(list(range(n-1))*3+[n-1]) if loop else [0]*160+list(range(n));first=len(order)-n
            for w,i in enumerate(order):
                G,X=fr[i];R=G[up];a=X[up]+R@(P[0]-J[up])
                if c.get('with'):lb,rb,wl,much=c['with'];R=R@part(R.T@between(G[rb],G[lb],wl),much)      # cloth over the thighs goes with them
                if p is None:p=[a.copy()]+[a+R@(P[j+1]-P[0]) for j in range(N)];v=[np.zeros(3)]*(N+1)
                h=dt if w>=160 or loop else 1/120;p[0]=a;Rp=R;out=[]
                for j in range(N):
                    want=p[j]+Rp@rest[j];kk=k[j] if np.ndim(k) else k;acc=kk*(want-p[j+1])-dr*v[j+1]+np.array([0,-g,0]);nv=v[j+1]+acc*h;q=p[j+1]+nv*h
                    lm=c.get('lim')     # how far it may swing from its rest
                    if lm:
                        w0=n_(Rp@rest[j]);qd=n_(q-p[j]);an=np.arccos(np.clip(w0@qd,-1,1));mx=np.radians(lm[j] if np.ndim(lm) else lm)
                        if an>mx:sd=n_(qd-w0*(qd@w0));q=p[j]+L[j]*(w0*np.cos(mx)+sd*np.sin(mx))
                    for b0,b1,r in c.get('hit',()):
                        A,E=X[b0],X[b1] if isinstance(b1,str) else X[b0]+G[b0]@np.array(b1);d=E-A;t=np.clip((q-A)@d/(d@d),0,1);z=q-A-d*t;l=np.linalg.norm(z);r_=r+c.get('r',0)
                        if l<r_:
                            o=G[up]@(P[j+1]-J[up]) if l<1e-3 else z;q=q+n_(o)*(r_-l)
                    for b0,b1,r in c.get('hit',()):      # and the middle of the link must clear them too
                        A,E=X[b0],X[b1];d=E-A;mq=(p[j]+q)/2;t=np.clip((mq-A)@d/(d@d),0,1);z=mq-A-d*t;l=np.linalg.norm(z);r_=r+c.get('r',0)
                        if 1e-3<l<r_:q=q+z/l*(r_-l)*1.0
                    q[1]=max(q[1],.015);q=p[j]+n_(q-p[j])*L[j];v[j+1]=np.clip((q-p[j+1])/h,-9,9);p[j+1]=q;Rp=least(Rp@rest[j],q-p[j])@Rp;out.append((Rp,p[j].copy()))
                if w>=first:
                    for b,(r_,x_) in zip(B,out):G[b]=r_;X[b]=x_

def write(tag,C,R,J,root='root',slide=()):     # the clips as build.mjs reads them, and the frames as strip.py and portrait.py do
    import json,pickle
    raw=[];o=[0];out=[];fr={};up=json.load(open(tag+'-bones.json'))['up']      # a sliding bone is kept as its place beside the bone it hangs from, which may itself turn
    def push(a):a=np.asarray(a,'<f4').ravel();raw.append(a);i=o[0];o[0]+=len(a);return i
    for n,c in R.items():out.append(dict(name=n,n=len(c['t']),t=push(c['t']),tracks=[[b,push(q)] for b,q in c['rot'].items()]+[['hips.move',push(c['move']['hips']-J[root])]]+[[b+'.move',push(np.array([G[up[b]].T@(X[b]-X[up[b]]) for G,X in c['frames']]))] for b in slide]));fr[n]=[(G,X) for G,X in c['frames']]
    np.concatenate(raw).tofile(tag+'-clips.bin');json.dump(out,open(tag+'-clips.json','w'));pickle.dump(fr,open(tag+'-frames.pkl','wb'));print({n:round(C[n][0],2) for n in R})
def figure(tag):     # the skeleton a figure was built on, as Mover wants it
    import json
    class Body:pass
    P=Body();i=json.load(open(tag+'.json'));b=json.load(open(tag+'-bones.json'));P.J={k:np.array(v) for k,v in i['joints'].items()};P.UP=b['up'];P.B=b['order'];return P
def run(tag,Mv,C,only=None,slide=()):     # every clip at once, one a core
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    global _one
    def _one(n):T,k,e,l=C[n];return n,Mv.clip(T,k,e,l)
    with ProcessPoolExecutor(int(__import__("os").environ.get("N","4")),mp_context=mp.get_context("fork")) as ex:write(tag,C,dict(ex.map(_one,only or list(C))),Mv.J,slide=slide)
