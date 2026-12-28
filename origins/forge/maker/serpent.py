# A body with no legs. A serpent here is a line through the middle of it, a thickness along that line, and one small picture of
# scales that repeats down its length, so the scales stay sharp and the pictures stay light. Used by illuyanka.py and incense.py.
#   Along the line, s is metres from the tip of the tail. The hips are where the neck leaves the coil: bones run up from there to
#   the head (neck_1..) and back from there to the tail (coil_1..).
import os,sys,json,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[HERE,os.path.join(HERE,'../flesh')]
from sculpt import *;from kit import *;from kit import n_
from move import carry,least
UP=np.array([0,1.,0])

def even(C,step=.01):      # the same line, walked in even steps
    k=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))];n=max(8,int(k[-1]/step));t=np.linspace(0,k[-1],n);return np.stack([np.interp(t,k,C[:,i]) for i in range(3)],1),t
def ride(C,backs,at,up=UP):      # which way his back faces all along the line: up where he lies, and carried round from there where he rises
    T=n_(np.gradient(C,axis=0));D=np.zeros_like(C);D[at]=n_(up-T[at]*(T[at]@up))
    for i in range(at+1,len(C)):D[i]=n_(least(T[i-1],T[i])@D[i-1])
    for i in range(at-1,-1,-1):q=least(T[i+1],T[i])@D[i+1];w=n_(up-T[i]*(T[i]@up));D[i]=n_(q*(1-backs)+w*backs);D[i]=n_(D[i]-T[i]*(D[i]@T[i]))
    return T,D

class Serpent:
    def __init__(s,C,hip,neck,coil,prefix='',B=None,up=UP):
        """C: the line, tail first. hip: how far along it the hips are. neck, coil: how many bones each way"""
        s.pre=prefix;s.C,s.t=even(np.asarray(C,float));s.hip=hip;s.h=int(np.argmin(abs(s.t-hip)));s.T,s.D=ride(s.C,.12,s.h,up);s.L=s.t[-1];s.up=up
        s.sn=np.linspace(hip,s.L,neck+1);s.sc=np.linspace(hip,0,coil+1)
        s.neck=[prefix+f'neck_{i}' for i in range(1,neck)]+[prefix+'head'];s.coil=[prefix+f'coil_{i}' for i in range(1,coil)]
        s.at=lambda q:np.stack([np.interp(q,s.t,s.C[:,i]) for i in range(3)],-1);s.hips=prefix+'hips'
    def bones(s,B,UPS,J,root='root'):
        B.append(s.hips);UPS[s.hips]=root;J[s.hips]=s.at(s.hip);p=s.hips
        for n,q in zip(s.neck,s.sn[1:]):B.append(n);UPS[n]=p;J[n]=s.at(q);p=n
        p=s.hips
        for n,q in zip(s.coil,s.sc[1:]):B.append(n);UPS[n]=p;J[n]=s.at(q);p=n
    def weigh(s,q,B,soft=.5):      # q: how far along each corner is. A bone turns what lies from it to the next, and hands over gently
        q=np.asarray(q,float);W=np.zeros((len(q),len(B)))
        N=[s.hips]+s.neck;k=np.r_[s.sn[:-1],s.L];C=[s.hips]+s.coil
        for lo,names,ks,sg in ((q>=s.hip,N,s.sn,1),(q<s.hip,C,s.sc,-1)):
            i=np.where(lo)[0];w=abs(ks[1]-ks[0]);u=np.clip((q[i]-s.hip)*sg/w,0,len(ks)-1-1e-6);u=u-.5+0*u;a=np.floor(u).astype(int);f=smooth(u-a,.5-soft,.5+soft)
            for o,v in ((a,1-f),(a+1,f)):
                o=np.clip(o,0 if sg>0 else 0,len(names)-1);W[i,[B.index(names[z]) for z in o]]+=v
        # at the hips themselves the two runs meet in the hips' own bone
        return W/W.sum(1,keepdims=True)
    def skin(s,r,sides=44,ring=.16,tile=1.,flat=1.,s0=.0,s1=None,shape=None):
        """r(s): thickness. Returns corners, faces, map, how far along, which way round (0 the back, pi the belly), normals"""
        s1=s.L if s1 is None else s1;q=[s0]
        while q[-1]<s1:q.append(q[-1]+max(.006,float(r(q[-1]))*ring))
        q=np.array(q)*(s1-s0)/(q[-1]-s0)+s0*(1-(s1-s0)/(q[-1]-s0));P=s.at(q);T=np.stack([np.interp(q,s.t,s.T[:,i]) for i in range(3)],-1);D=np.stack([np.interp(q,s.t,s.D[:,i]) for i in range(3)],-1);T=n_(T);D=n_(D-T*(D*T).sum(1,keepdims=True));S=np.cross(T,D)
        R=np.array([float(r(z)) for z in q]);a=np.linspace(-np.pi,np.pi,sides+1);k=np.ones((len(q),sides+1)) if shape is None else shape(q[:,None],a[None])
        V=(P[:,None]+(R[:,None]*k)[...,None]*(np.cos(a)[None,:,None]*D[:,None]*flat+np.sin(a)[None,:,None]*S[:,None])).reshape(-1,3)
        v=np.r_[0,np.cumsum(np.diff(q)/(2*np.pi*(R[1:]+R[:-1])/2))]*tile;m=sides+1;U=np.stack(np.broadcast_arrays((a/(2*np.pi)+.5)[None],v[:,None]),-1).reshape(-1,2)
        i=np.arange((len(q)-1)*m).reshape(-1,m)[:,:-1].ravel();F=np.vstack([np.c_[i,i+m,i+1],np.c_[i+1,i+m,i+m+1]]);N=normals(V,F)
        if (N*(V-np.repeat(P,m,0))).sum()<0:F=F[:,::-1];N=-N
        for j in range(len(q)):N[j*m]=N[j*m+sides]=n_(N[j*m]+N[j*m+sides])
        s.v_at=lambda z:np.interp(z,q,v);return V,F,U,np.repeat(q,m),np.tile(a,len(q)),N
    def spot(s,q,a,R):      # a place on his skin: how far along, which way round, how thick there. Gives the place, outward, and toward the tail
        T=n_(np.array([np.interp(q,s.t,s.T[:,i]) for i in range(3)]));D=np.array([np.interp(q,s.t,s.D[:,i]) for i in range(3)]);D=n_(D-T*(D@T));o=np.cos(a)*D+np.sin(a)*np.cross(T,D);return s.at(q)+o*R,o,-T

# ------------------------------------------------------------------ the picture of his scales. Across it is once round him (the back in the middle, the belly at both edges); down it repeats.
def scales(file,n=1024,m=1024,back=26,rows=22,belly=.17,tone=None,seed=3,keel=.5,rough=(.30,.62),plate=2,deep=1.,scute=1.):
    """back: scales across the back; rows: scales down one repeat; belly: half the width of the belly plates, as a part of the whole way round; tone(kind, around, random (3), y, x) gives a colour"""
    r=np.random.default_rng(seed);u=(np.arange(n)+.5)/n-.5;v=(np.arange(m)+.5)/m;U,V=np.meshgrid(u,v);H=np.full((m,n),-1.,'f4');Id=np.zeros((m,n,3),'f4');Yl=np.zeros((m,n),'f4');Xl=np.zeros((m,n),'f4');K=np.zeros((m,n),'i1');best=np.full((m,n),-9.,'f4')
    span=.5-belly+.012;w=2*span/back;rows=rows+rows%2;l=1/rows;J=r.normal(size=(rows,back+2,6))
    # scales on the back are small and close, those low on the flank are broad
    warp=lambda x:np.sign(x)*span*(abs(x)/span)**1.18;inv=lambda x:np.sign(x)*span*(abs(x)/span)**(1/1.18)
    uu=inv(np.clip(U,-span,span));c=uu/w
    for dj in range(-2,3):
        j=np.floor(V/l).astype(int)+dj;jm=j%rows;of=.5*(j%2);
        for di in (-1,0,1):
            i=np.floor(c-of+.5).astype(int)+di;im=np.clip(i+back//2,0,back+1);g=J[jm,im];x=(c-of-i-.05*g[...,3])*1.0;y=(V/l-j-.06*g[...,4])/2.05      # each lies under the one before it, and runs two rows long; its tip points to the tail (down the picture is toward the head, so y is turned)
            y=1-y;half=.62*np.where(y<.45,.80+.20*np.sin(np.clip(y/.45,0,1)*np.pi/2),np.sqrt(np.clip(1-((np.clip(y,.45,1)-.45)/.57)**2.3,0,1)));k=(y>0)&(y<1)&(abs(x)<half)&(abs(U)<span);k&=y>best
            q=np.clip(abs(x)/(half+1e-3),0,1);h=.30+.50*y+.42*(1-q**2.4)*(1-.35*y)+keel*.22*np.exp(-(x/.075)**2)*smooth(y,.05,.3)*(1-smooth(y,.82,.98))*(1-smooth(abs(U),.22,.34))-.30*smooth(y,.90,1.)-.28*smooth(q,.80,1.)+.05*g[...,5]
            best=np.where(k,y,best);H=np.where(k,h,H);Id=np.where(k[...,None],g[...,:3],Id);Yl=np.where(k,y,Yl);Xl=np.where(k,q,Xl);K=np.where(k,1,K)
    # the belly: broad plates right across, each edge lying over the next
    ub=np.where(U>0,U-.5,U+.5);pl=rows//plate;lb=1/pl;Jb=r.normal(size=(pl,6))
    for dj in range(-1,3):
        x=ub/belly;j=np.floor(V/lb).astype(int)+dj;g=Jb[j%pl];y=1-(V/lb-j-.03*g[...,4]+.30*x*x)/1.5;k=(y>0)&(y<1)&(abs(x)<1)&(y>np.where(K==2,best,-9))
        h=(.55+.42*y+.10*(1-x*x)-.34*smooth(y,.93,1.)-.40*smooth(abs(x),.90,1.))*scute;best=np.where(k,y,best);H=np.where(k,h,H);Id=np.where(k[...,None],g[...,:3],Id);Yl=np.where(k,y,Yl);Xl=np.where(k,abs(x),Xl);K=np.where(k,2,K)
    f=lambda s_:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(m,n)),s_,mode='wrap'));g1,g2,g3,g9=f(.8),f(3),f((6,1.2)),f(30)
    skin=H<0;H=np.where(skin,.0,H);H=nd.gaussian_filter(H,.8,mode='wrap')+.012*g1+.020*g3*(K==1)+.014*g2
    hh=H*deep*n/1024*7.;gx=(np.roll(hh,-1,1)-np.roll(hh,1,1))*.5;gy=(np.roll(hh,-1,0)-np.roll(hh,1,0))*.5;z=1/np.sqrt(1+gx**2+gy**2);save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),file+'-n.png')
    c=tone(K,abs(U)*2,Id,Yl,Xl);occ=np.clip((nd.gaussian_filter(H,5,mode='wrap')-H)*1.5,-.15,.75);c=c*(1-occ)[...,None];c=np.where(skin[...,None],c*.22,c)*(1+.05*g1+.07*g3*(K==1)+.05*g2+.06*g9)[...,None];save(c,file+'-c.png')
    ro=np.clip(rough[0]+(rough[1]-rough[0])*np.clip(occ*1.2+.25+.12*g2+.2*skin,0,1),0,1);save(np.stack([np.ones_like(ro),ro,np.zeros_like(ro)],-1),file+'-s.png');return dict(c=file+'-c.png',n=file+'-n.png',s=file+'-s.png',rough=1,metal=0,size=n,bumps=n,shine=512,q=88)

# ------------------------------------------------------------------ a head's own scales: a plate round every seed, small where the seeds are close
def plates(p,seeds,tree=None,sharp=.16):      # for points p: which plate, how near its edge (0 on it), and how far from its middle
    tree=tree or cKDTree(seeds);d,i=tree.query(p,3);e=(d[:,1]-d[:,0])/(d[:,1]+d[:,0]+1e-9);return i[:,0],smooth(e,.0,sharp),e

# ------------------------------------------------------------------ how he moves
from move import Mover,eu,part,between,Rt
class Slither(Mover):
    """The coil is laid afresh along its line in every frame, always the same length, and the neck is bent from the hips up.
    slide   metres the whole body has run forward along its own line      loose  the coil opens (1 = a tenth wider)      flat  it sinks
    turn    the coil turned on the spot      lean (x, z)  how far the top of the coil leans      wave (much, phase)  a ripple running down it      tail (much, phase)
    n1 n2 n3  the neck at its root, its middle and its top: nod forward, turn left, lean left, in degrees from how he rests      head  its own way in the world      jaw"""
    BASE=dict(hips=(0,0,0),slide=(0,),loose=(0,),flat=(0,),turn=(0,),lean=(0,0),wave=(0,0),tail=(0,0),n1=(0,0,0),n2=(0,0,0),n3=(0,0,0),head=(0,0,0),jaw=(0,))
    def __init__(s,P,S,line,floor,chains=(),stand={},extra=None):
        """line(v): the coil's line for these numbers, tail first and running on past the hips; floor(s): his thickness"""
        s.P=P;s.S=S;s.J=P.J;s.UP=P.UP;s.chains=list(chains);s.stand={**s.BASE,**stand};s.kids=[b for b in P.B if b not in {q for c in s.chains for q in c['bones']}];s.line=line;s.thick=floor;s.extra=extra
        N=[S.hips]+S.neck;s.nf=np.linspace(0,1,len(N));ti=lambda q:(n_(np.array([np.interp(q,S.t,S.T[:,i]) for i in range(3)])),n_(np.array([np.interp(q,S.t,S.D[:,i]) for i in range(3)])))
        s.rest=lambda a,b:(n_(S.at(b)-S.at(a)),ti((a+b)/2)[1]);s.hold={}
    def lay(s,v,G,X):
        S=s.S;C=s.line(v);C,t=even(C,.04);h=S.hip+float(v['slide'][0]);at=lambda q:np.array([np.interp(q,t,C[:,i]) for i in range(3)]);ih=int(np.argmin(abs(t-h)));T,D=ride(C[:ih+8],.12,min(ih,len(C)-2),S.up);dat=lambda q:n_(np.array([np.interp(q,t[:len(D)],D[:,i]) for i in range(3)]))
        # walk back from the hips in steps of a bone's length
        p=at(h)+v['hips'];q=h;names=[S.hips]+S.coil;X[S.hips]=p.copy();k=S.sc
        t0,d0=s.rest(k[1],k[0]);e=.12;G[S.hips]=carry(*s.rest(S.hip-e,S.hip+e),n_(at(h+e)-at(h-e)),dat(h));X_=p
        for i,n in enumerate(names):
            L=np.linalg.norm(S.at(k[i])-S.at(k[i+1]));a=X_
            z=np.linspace(q-L*1.25,q-L*.8,24);pts=np.stack([np.interp(z,t,C[:,j]) for j in range(3)],1)+v['hips'];o=z<0;pts[o]=pts[o]+(z[o]*1.)[:,None]*n_(C[3]-C[0]);j=int(np.argmin(abs(np.linalg.norm(pts-a,axis=1)-L)));b=a+n_(pts[j]-a)*L;q=z[j]
            if i:G[n]=carry(*s.rest(k[i+1],k[i]),n_(a-b),dat(max(q+L/2,0)));X[n]=a
            else:      # the hips' own bone looks both ways; the first length of coil hangs from it as it lies
                b=a+G[S.hips]@(S.at(k[1])-S.at(k[0]))
                z=np.linspace(q-L*.35,q+L*.35,41);q=z[int(np.argmin(np.linalg.norm(np.stack([np.interp(z,t,C[:,j]) for j in range(3)],1)+v['hips']-b,axis=1)))]
            X_=b
    def solve(s,v):
        J=s.J;S=s.S;G={'root':np.eye(3)};X={'root':np.zeros(3)};s.lay(v,G,X);H=G[S.hips]
        at=lambda n:X[s.UP[n]]+G[s.UP[n]]@(J[n]-J[s.UP[n]])
        K=PchipInterpolator([0,.22,.60,1.],np.array([[0,0,0],v['n1'],v['n2'],v['n3']]));n=len(S.neck);R0=part(H,1.)
        for i,b in enumerate(S.neck[:-1]):
            f=(i+1)/n;a=K(f);X[b]=at(b);G[b]=eu(a)@part(R0,max(0,1-f*1.6))
        b=S.neck[-1];X[b]=at(b);G[b]=eu(v['head'])
        for b in s.kids:
            if b in G:continue
            X[b]=at(b);G[b]=G[s.UP[b]]@(eu((float(v['jaw'][0]),0,0)) if b.endswith('jaw') else np.eye(3))
        if s.extra:s.extra(s,v,G,X)
        return G,X
from scipy.interpolate import PchipInterpolator
