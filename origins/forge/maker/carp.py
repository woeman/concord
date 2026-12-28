# The hind half of a great carp, for anyone who is a fish from the waist: one long line from the waist to the fluke, a sleeve of skin round it,
# every scale laid on its own like a roof tile, and fins that are thin sheets of web with real spines through them.
from kit import *;from gear import *;from sculpt import curve
from scipy.interpolate import PchipInterpolator as Pc
def pic_scales(tag,tex,rough=.40,metal=.15,size=512,seed=3):      # four scales on one sheet, root at the top: ribs that fan, rings of growth, a worn bright rim
    n=512;out=np.zeros((2*n,2*n,3));hh=np.zeros((2*n,2*n));r=np.random.default_rng(seed)
    for q in range(4):
        y,x=np.mgrid[:n,:n];u=(x+.5)/n*2-1;v=(y+.5)/n;nz=Noise(seed*9+q);P_=np.stack([u,v,0*u],-1);w=.10*nz(P_,3,2);an=np.arctan2(u,v+.25)+w*.25;d=np.hypot(u*.92,(v+.10)*1.02)+w*.10
        rib=np.cos(an*34+q)*.5+.5;ring=np.cos(d*42+3*w)*.5+.5;fan=smooth(v,.30,.60)*np.exp(-(u/.75)**4);edge=np.minimum(1-np.abs(u),1-v)      # how far in from the rim the picture lies
        rim=np.exp(-((d-.98)/.055)**2)*(v>.3);c=.40+.52*smooth(v,.12,.72);c=c*(1-.30*rib*fan)*(1-.10*ring)*(1+.09*nz(P_,7,2))+.30*rim-.42*smooth(d,1.03,1.10);out[(q//2)*n:(q//2+1)*n,(q%2)*n:(q%2+1)*n]=c[...,None]*np.array([1.,.985+.02*(q%2),.96+.03*(q//2)])
        hh[(q//2)*n:(q//2+1)*n,(q%2)*n:(q%2+1)*n]=2.6*(1-rib)*fan+1.1*(1-ring)+3.*rim+.8*nz(P_,24,2)
    save(np.clip(out,0,1),tag+'-shingle-c.png');gx,gy=np.gradient(nd.gaussian_filter(hh,1.2),axis=1)*1.6,np.gradient(nd.gaussian_filter(hh,1.2),axis=0)*1.6;z=1/np.sqrt(1+gx**2+gy**2);save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),tag+'-shingle-n.png');tex['shingle']=dict(c=tag+'-shingle-c.png',n=tag+'-shingle-n.png',rough=rough,metal=metal,size=size,bumps=size)
def pic_fins(tag,tex,web,root,ray,rough=.45,metal=0.,size=768,rays=9,torn=1.,seed=5,glow=0.):      # two fins on one sheet, root at the top. web, root, ray: colours
    n=1024;out=np.zeros((n,n,4));hh=np.zeros((n,n));w=n//2
    for q in range(2):
        r=np.random.default_rng(seed+q);y,x=np.mgrid[:n,:w];u=(x+.5)/w*2-1;v=(y+.5)/n;P_=np.stack([u,v*1.7,0*u+q],-1);nz=Noise(seed*5+q);b=(u*.5+.5)*rays+.12*nz(P_,2.2)*v;k=np.clip(np.floor(b),0,rays-1).astype(int);f=b-k-.5;ln=.975-.06*torn*r.random(rays);cut_=r.uniform(.02,.075,rays)*torn;af=np.abs(f)
        end=ln[k]-(.5-af)*2*0-cut_[k]*(1-(af*2)**2);end=end-.035*torn*smooth(nz(P_,9.),.5,1.4);a=(v<end)*(np.abs(u)<.985);rayh=np.exp(-((af-.5)/.085)**2);half=np.exp(-((af-.5+.30*smooth(v,.35,.95))/.05)**2)*smooth(v,.30,.5);fine=.5+.5*np.sin(b*31+2.5*np.sin(v*11+k))
        m=smooth(v+.10*nz(P_,2.),.02,.62)[...,None];c=root*(1-m)+web*m;c=c*(.70+.20*fine+.20*(af*2)+.12*nz(P_,5,2))[...,None];g=np.clip(rayh*.9+half*.55,0,1)[...,None];c=c*(1-g*.8)+ray*(1-.25*(1-m))*g*.8;t=np.exp(-((end-v)/.030)**2)[...,None];c=c*(1-.55*t)+ray*1.05*.55*t;out[:,q*w:(q+1)*w]=np.dstack([np.clip(c,0,1),a]);hh[:,q*w:(q+1)*w]=3.4*rayh+1.6*half+.4*fine
    save(out,tag+'-fin-c.png');h=nd.gaussian_filter(hh,1.);gx,gy=np.gradient(h,axis=1)*2.2,np.gradient(h,axis=0)*2.2;z=1/np.sqrt(1+gx**2+gy**2);save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),tag+'-fin-n.png');tex['fin']=dict(c=tag+'-fin-c.png',n=tag+'-fin-n.png',rough=rough,metal=metal,mask=1,size=size,bumps=size//2)
class Carp:
    """pts: the line from the waist down; deep, wide: half his depth at each, and half his width as a part of it. waist(y,a): how far out the man's own skin is, where he turns into the fish between heights blend"""
    def __init__(s,FG,pts,deep,wide,around=20,n=241,waist=None,blend=(.9,1.),mid=(0,-.005),seed=1):
        s.FG=FG;s.L=L=curve(pts,n);k=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.array(pts,float),axis=0),axis=1))];k/=k[-1];u=np.linspace(0,1,n);s.n=n;s.G=Pc(k,deep)(u);s.Q=Pc(k,wide)(u);s.T=n_(np.gradient(L,axis=0));s.X=n_(np.array([1.,0,0])-s.T*s.T[:,:1]);s.D=np.cross(s.T,s.X);s.arc=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))];s.N=around;s.rng=np.random.default_rng(seed);s.pit=2*np.pi*np.sqrt((s.G**2+(s.G*s.Q)**2)/2)/around;s.waist=waist;s.bl=blend;s.mid=mid
        if waist is not None:s.tb={};
        for i in range(n if waist is not None else 0):
            if L[i,1]>blend[0]-.02:a=np.linspace(0,2*np.pi,33);s.tb[i]=waist(np.full(32,L[i,1]),np.pi/2-a[:-1])
        if waist is not None and s.tb:      # smoothed both ways, so that the first scales lie flat on him, and never inside him
            k=sorted(s.tb);t=np.array([s.tb[i] for i in k]);g=nd.gaussian_filter(t,(3,1.2),mode=('nearest','wrap'));g=g+np.clip(nd.gaussian_filter(t-g,(3,.8),mode=('nearest','wrap')),0,None)
            for i,q in zip(k,g):s.tb[i]=q
    def ring(s,i,a,off=0.):
        i=int(round(np.clip(i,0,s.n-1)));a=np.atleast_1d(a);g=s.G[i]+off;P=s.L[i]+g*(np.cos(a)[:,None]*s.X[i]*(s.G[i]*s.Q[i]+off)/g+np.sin(a)[:,None]*s.D[i])
        if s.waist is not None and i in s.tb:
            t=s.tb[i];r=np.interp(a%(2*np.pi),np.linspace(0,2*np.pi,33),np.r_[t,t[:1]])+off;B=np.c_[s.mid[0]+np.cos(a)*r,np.full(len(a),s.L[i,1]),s.mid[1]+np.sin(a)*r];k=float(smooth(s.L[i,1],*s.bl));o=s.mid+np.zeros(2);rp=np.hypot(P[:,0]-o[0],P[:,2]-o[1]);rb=np.hypot(B[:,0]-o[0],B[:,2]-o[1]);P=np.where((rb>rp)[:,None],B*min(1,k*3)+P*(1-min(1,k*3)),P*(1-k)+B*k)      # the man's own hips never show through
        return P
    def out(s,i,a):e=.02;i=np.clip(i,1,s.n-2);p,q=s.ring(i,a+e)-s.ring(i,a-e),s.ring(i+1,a)-s.ring(i-1,a);n=n_(np.cross(q,p));o=s.ring(i,a)-s.L[int(round(i))];return n*np.sign((n*o).sum(1,keepdims=True)+1e-9)
    def joints(s,names,at):s.jn=names;s.ja=np.array(at,float)      # at: where on the line each joint stands
    def w(s,i,soft=.5):      # how the line's own joints share each place on it
        i=np.atleast_1d(np.asarray(i,float));B=s.FG.B;W=np.zeros((len(i),len(B)));k=np.interp(i,s.ja,np.arange(len(s.ja)));lo=np.minimum(k.astype(int),len(s.ja)-2);f=smooth(k-lo,soft-.5,soft+.5) if soft!=.5 else (k-lo)
        for c,g in ((lo,1-f),(lo+1,f)):W[np.arange(len(i)),[B.index(s.jn[q]) for q in c]]+=g
        return W
    def up(s,y):return int(np.argmin(np.abs(s.L[:s.n//2,1]-y)))
    def at(s,f):return int(np.argmin(np.abs(s.arc/s.arc[-1]-f)))
    def sleeve(s,tone,mat='silk|shingle',start=0,step=3,sides=32,sink=.004,top=None):
        ks=np.unique(np.r_[np.arange(start,s.n,step),s.n-1]);A=np.linspace(0,2*np.pi,sides+1);X=np.vstack([s.ring(i,A,-sink) for i in ks]);m=sides+1;F=np.array([q for r in range(len(ks)-1) for j in range(sides) for q in ((r*m+j,r*m+j+1,r*m+m+j),(r*m+j+1,r*m+m+j+1,r*m+m+j))]);N=normals(X,F);c=np.repeat(s.L[ks],m,0)
        if ((X-c)*N).sum()<0:F=F[:,::-1];N=-N
        for r in range(len(ks)):N[r*m]=N[r*m+sides]=n_(N[r*m]+N[r*m+sides])
        W=np.repeat(s.w(ks),m,0);W=top(X,W) if top else W;s.FG.put(mat,X,F,np.full((len(X),2),.25)+np.c_[np.tile(A/6.283,len(ks))*.12,np.repeat(ks/s.n,m)*.12],W,tone(np.repeat(ks,m),np.full(len(X),.4),np.tile(A,len(ks)))*.62,N)
    def rows(s,first=0,pitch=.66):      # where each row of scales lies on the line
        o=[float(first)];
        while o[-1]<s.n-3:i=int(o[-1]);o.append(np.interp(s.arc[i]+(o[-1]-i)*(s.arc[min(i+1,s.n-1)]-s.arc[i])+pitch*s.pit[i],s.arc,np.arange(s.n)))
        return o[:-1]
    def scales(s,tone,first=0,ragged=None,size=(1.30,1.62),lift=.006,tilt=.10,mat='silk|shingle',jitter=.05,top=None,cols=5,keep=None,cup=.16,last=None):
        """tone(i,I,a): colours for places on the line, a number for each scale, and the angle round it (0 his left, pi/2 his belly). ragged(a): how many rows from the first are missing there"""
        r=s.rng;ii=[];aa=[]
        for q,i in enumerate(s.rows(first)):
            if last is not None and i>last:break
            for j in range(s.N):
                a=(j+.5*(q%2))/s.N*2*np.pi
                if (ragged is not None and q<ragged(a)) or (keep is not None and not keep(i,a)):continue
                ii.append(i);aa.append(a)
        ii=np.array(ii);aa=np.array(aa);R=np.round(ii).astype(int);p=np.vstack([s.ring(i,a) for i,a in zip(ii,aa)]);no=np.vstack([s.out(i,a) for i,a in zip(ii,aa)]);W=s.w(ii);W=top(p,W) if top else W;w=s.pit[R];s.shingle(p,no,s.T[R],w*size[0],w*size[1],tone(ii,r.random(len(ii)),aa),W,lift*np.clip(w/.055,.4,1.3)*(lie:=1 if s.waist is None else .25+.75*smooth(-p[:,1],-s.bl[1]-.02,-s.bl[0]+.06)),tilt*lie,mat,jitter,cols,cup);return p
    def shingle(s,p,no,d,w,h,C,W,lift,tilt,mat='silk|shingle',jitter=.05,cols=5,cup=.16):
        r=s.rng;n=len(p);d=n_(d-no*(d*no).sum(1,keepdims=True)+r.normal(size=(n,3))*jitter);d=n_(d-no*(d*no).sum(1,keepdims=True));la=np.cross(d,no);w,h,lift,tilt=[np.broadcast_to(q,(n,)) for q in (w,h,lift,tilt)];V,hw=(np.array([0,.42,.74,.94,1.]),np.array([.74,1.,.94,.60,.30])) if cols>4 else (np.array([0,.50,.88,1.]),np.array([.80,1.,.74,.36]));U=np.linspace(-1,1,cols);P=[];N=[];T=[]
        for v,k in zip(V,hw):
            for u in U:
                x=u*k;dip=(v==1.)*1.;P.append(p+la*(x*w*.5)[:,None]+d*((v-.16)*h)[:,None]+no*(lift*(.15+v)-cup*w*x*x*.5+v*h*tilt+.05*w*np.sin(np.pi*min(v*1.1,1))-dip*lift*1.3)[:,None]);N.append(n_(no+la*(x*.62)+d*(.55*(v-.35)+.5*dip)));T.append((x*.485+.5,.01+.975*v))
        q=len(P);P=np.array(P).transpose(1,0,2).reshape(-1,3);N=np.array(N).transpose(1,0,2).reshape(-1,3);f=np.array([z for a in range(len(V)-1) for b in range(cols-1) for z in ((a*cols+b,(a+1)*cols+b,a*cols+b+1),(a*cols+b+1,(a+1)*cols+b,(a+1)*cols+b+1))]);F=(np.arange(n)[:,None,None]*q+f).reshape(-1,3);fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])
        if (fn*N[F[:,0]]).sum()<0:F=F[:,::-1]
        cell=r.integers(0,4,n);T=np.array(T);UV=np.stack([(T[None,:,0]+(cell%2)[:,None])*.5,(T[None,:,1]+(cell//2)[:,None])*.5],-1).reshape(-1,2);s.FG.put(mat,P,F,UV,np.repeat(W,q,0),np.repeat(np.clip(C,0,1),q,0),N)
    def sail(s,base,tip,W0,W1,face,cell=0,bow=.05,rows=8,cols=11,spines=5,thick=.006,tone=1.,ray=None,curl=0.,mat='silk|fin',smat='silk|shingle',reach=.90,wave=.0,both=False):
        """a fin: a sheet from the curve base to the curve tip, bowed toward face, with spines standing through it. W0, W1: weights at the root (one a corner, or one) and at the edge"""
        base,tip=np.array(base,float),np.array(tip,float);res=lambda C:np.stack([np.interp(np.linspace(0,1,cols),np.linspace(0,1,len(C)),C[:,k]) for k in range(3)],1) if len(C)!=cols else C;a=curve(base,cols) if len(base)>2 else res(base);b=curve(tip,cols) if len(tip)>2 else res(tip);face=n_(np.asarray(face,float));v=np.linspace(0,1,rows)[:,None,None];u=np.linspace(0,1,cols);sz=np.linalg.norm(b-a,axis=1).mean()
        X=a[None]*(1-v)+b[None]*v+face*(bow*sz*np.sin(np.pi*v*.9)+curl*sz*v**2+wave*sz*v*np.cos(u*np.pi*6)[None,:,None]);W0=np.atleast_2d(W0);W0=np.repeat(W0,cols,0) if len(W0)==1 else np.stack([np.interp(u,np.linspace(0,1,len(W0)),W0[:,k]) for k in range(W0.shape[1])],1);W1=np.atleast_2d(W1);W1=np.repeat(W1,cols,0) if len(W1)==1 else np.stack([np.interp(u,np.linspace(0,1,len(W1)),W1[:,k]) for k in range(W1.shape[1])],1);k=smooth(v,.0,.55);W=(W0[None]*(1-k)+W1[None]*k)
        F=np.array([q for i in range(rows-1) for j in range(cols-1) for q in ((i*cols+j,i*cols+j+1,i*cols+cols+j),(i*cols+j+1,i*cols+cols+j+1,i*cols+cols+j))]);Y=X.reshape(-1,3);N=normals(Y,F)
        if (N@face).sum()<0:F=F[:,::-1];N=-N
        c=(.62+.38*smooth(v,0,.35))*np.ones((rows,cols,3))*tone;s.FG.put(mat,Y,F,np.stack([np.broadcast_to((cell+.01+.98*u)/2,(rows,cols)),np.broadcast_to(.004+.992*v[...,0],(rows,cols))],-1).reshape(-1,2),W.reshape(-1,W.shape[-1]),c.reshape(-1,3),N)
        ray=np.asarray(ray if ray is not None else np.ones(3),float)
        for j in np.linspace(0,cols-1,spines) if spines else ():
            i=int(j);f=j-i;q=min(i+1,cols-1);C=X[:,i]*(1-f)+X[:,q]*f;w=W[:,i]*(1-f)+W[:,q]*f;m=rows;t=np.linspace(0,1,m);C=np.array([np.interp(t*reach,t,C[:,k]) for k in range(3)]).T;C[0]-=(C[1]-C[0])*.12;P,Fq,U,Nq=tube(C,thick*(1.15-.95*t**1.3)*(1.35 if j in (0,cols-1) else 1.),6);id_=np.r_[np.repeat(np.arange(m),7),[0,m-1]];s.FG.put(smat,P,Fq,np.c_[U[:,0]*.1+.2,.30+U[:,1]*.12],w[id_],ray*(.70+.40*U[:,1:2]),Nq)
        return X
