# Torn cloth, locks of hair and rough rock, for people who live out of doors. Everything is written into a kit.Figure.
from person import *;from clay import *;from gear import *
def mud(r,g):      # coarse cloth stiff with old dirt
    n=512;y,x=np.mgrid[:n,:n];w=np.sin(x*np.pi/3.2)*np.where((y//3.2)%2<1,1,-1);cake=smooth(g(26)+.5*g(9),.1,1.1);return (.84+.07*g(22)+.05*g(4)+.07*w*(1-.6*cake)-.12*cake)[...,None]*np.array([1,.985,.96]),1.6*w*(1-.7*cake)+1.0*g(4)+1.2*cake
def bark(r,g):n=512;y,x=np.mgrid[:n,:n];q=np.abs(np.sin(x*2*np.pi/n*11+1.5*g(30)+.5*g(9)));k=smooth(q,.10,.55);return (.42+.55*k+.09*g(3)+.07*g(14))[...,None]*np.array([1,.97,.93]),5*k+1.2*g(3)
def strands(r,g):y,x=np.mgrid[:256,:256];q=np.sin(x*2*np.pi/256*9+1.2*g(20))*.5+.5;return (.74+.26*q+.05*g(2))[...,None]*np.ones(3),4*q+.5*g(2)
def grain(r,g):po=smooth(g(1.2),1.7,2.4);b,c,e=g(18),g(5),g(.8);return (.93+.05*b+.05*c+.04*e-.25*po)[...,None]*np.array([1,.985,.965]),1.3*b+.8*c+.25*e-1.6*po
TILES=dict(mud=(mud,512,384,.95,.35),bark=(bark,512,320,.95,.35),hair=(strands,256,128,.62,.35),grain=(grain,512,320,.85,.3))
class Rags:
    def __init__(s,FG,SM,P,V,F,W,tiles=('mud','hair','grain')):
        s.FG,s.SM,s.P=FG,SM,P;s.V,s.F,s.W=V,F,W;s.arm=W[:,[i for i,b in enumerate(P.B[:W.shape[1]]) if b.startswith(('arm','fist','index','thumb')) and 'collar' not in b]].sum(1);s.TR=F[s.arm[F].max(1)<.35];s.torso=bvh(V,s.TR[V[s.TR][:,:,1].max(1)>.70]);s.all=bvh(V,F)
        for k in tiles:f,n,z,ro,bu=TILES[k];tile(FG.tag+'-'+k,FG.tex,f,n,z,ro,bu,two=1);FG.tex[k]=FG.tex.pop(FG.tag+'-'+k)
    def pick(s,n,k):return s.FG.bone(n,k)
    def girth(s,y,a,far=.7):
        o=[];a=np.atleast_1d(a);y=np.broadcast_to(y,a.shape)
        for q,h in zip(a,y):d=np.array([np.sin(q),0,np.cos(q)]);t=s.torso.ray_cast(tuple(np.array([0,h,-.005])+d*far),tuple(-d),far);o.append(far-t[3] if t[0] is not None else np.nan)
        o=np.array(o);b=np.isnan(o)
        if b.any() and not b.all():o[b]=np.interp(np.where(b)[0],np.where(~b)[0],o[~b])
        return o
    def joints(s,top,hem,n=8):      # hanging joints for a skirt; call before anything is put
        s.top,s.hem,s.n=top,hem,n;A=np.arange(n)/n*2*np.pi;r=s.girth(top-.05,A)+.03
        for i,a in enumerate(A):d=np.array([np.sin(a),0,np.cos(a)]);s.P.add(f'kilt_{i}_1','hips',np.array([0,top-.05,-.005])+d*r[i]);s.P.add(f'kilt_{i}_2',f'kilt_{i}_1',np.array([0,(top+hem)/2-.02,-.005])+d*(r[i]+.05))
    def kw(s,X):
        n=s.n;B=s.P.B;a=np.arctan2(X[:,0],X[:,2]+.005)%(2*np.pi);f=a/(2*np.pi)*n;i=np.floor(f).astype(int);t=f-i;t=t*t*(3-2*t);y=X[:,1];mid=(s.top+s.hem)/2-.02;lo=smooth(-y,-(mid+.08),-(mid-.08));hip=smooth(y,s.top-.13,s.top-.04);W=np.zeros((len(X),len(B)))
        for c,w in ((i%n,1-t),((i+1)%n,t)):
            for k,q in ((1,1-lo),(2,lo)):W[np.arange(len(X)),[B.index(f'kilt_{z}_{k}') for z in c]]+=w*q*(1-hip)
        W[:,B.index('hips')]+=hip;return W
    def skirt(s,tone,nU=130,nV=20,folds=20,over=.42,flare=.07,slim=1.,rag=.21,seed=1,frames=22,mat='silk|mud'):      # torn into tongues, hung by the simulation
        top,hem,TR,bv=s.top,s.hem,s.TR,s.V;r=np.random.default_rng(seed);TH=np.linspace(-.18,2*np.pi-.18+over,nU);fo=np.cumsum(r.uniform(.45,1.55,nU));fo=fo/fo[-1]*2*np.pi*folds;leg=bv[np.unique(TR)];g=lambda q:(lambda b:b/b.std())(nd.gaussian_filter1d(r.normal(size=nU),q));tear=np.zeros(nU);i=0
        while i<nU:w=int(r.integers(5,17));k=np.arange(w);tip=r.uniform(.25,.75)*w;tear[i:i+w]=(r.uniform(0,.75)+r.uniform(.45,1.25)*np.abs((k-tip)/w)**.85*1.35)[:max(0,min(w,nU-i))];i+=w
        ln=(top-hem)*(1-rag*np.clip(.15*g(9)+tear,-.2,2.2));out=smooth(TH,2*np.pi-.45,2*np.pi-.05)*.022;ys=np.linspace(0,1,nV)
        base=np.array([((lambda q:((q[:,[0,2]]+[0,.005])@np.c_[np.sin(TH),np.cos(TH)].T).max(0))(leg[np.abs(leg[:,1]-(top-(top-hem)*v))<.035])) for v in ys]);base=np.maximum.accumulate(nd.gaussian_filter1d(base,1.5,axis=0),axis=0)*.35+base*.65;cone=base[1]+ys[:,None]*nd.gaussian_filter1d(np.max((base-base[1])[6:]/ys[6:,None],axis=0),9);base=base*(1-smooth(ys,.1,.45)[:,None])+cone*smooth(ys,.1,.45)[:,None]
        base=base[1]+(base-base[1])*slim;X=np.array([np.c_[np.sin(TH)*(rr:=b+.018+out+flare*v+.024*(np.sin(fo)*.5+.5)*smooth(v,.02,.35)),top-ln*v,np.cos(TH)*rr-.005] for v,b in zip(ys,base)]).reshape(-1,3);F=np.array([q for i in range(nV-1) for j in range(nU-1) for q in ((i*nU+j,i*nU+nU+j,i*nU+j+1),(i*nU+j+1,i*nU+nU+j,i*nU+nU+1+j))]);v=np.repeat(ys,nU);u=np.tile(np.linspace(0,1,nU),nV);X=drape(X,F,(v<.07)*1.,[(bv,TR[bv[TR][:,:,1].max(1)<top+.08])],frames=frames,thick=.009,stiff=14.);N=normals(X,F)
        if (N*(X*[1,0,1])).sum()<0:F=F[:,::-1];N=-N
        fold=np.sin(np.tile(fo,nV))*.5+.5;c=tone*(.62+.46*fold)[:,None]*(1-.42*smooth(v,.55,1.05)[:,None]*np.array([.8,1,1.1]))*(1+.05*r.normal(size=(len(v),1)));s.FG.put(mat,X,F,np.c_[u*7.,v*3.2],s.kw(X),c,N);G=X.reshape(nV,nU,3)[-1];s.SM.bead(G,.0070,mat,tone*.55,s.kw(G),5,False,step=.016)
    def roll(s,y,r,tone,seed,lift=0.,amp=.012,mat='silk|mud',up=.3):      # twisted cloth round the waist
        A=np.linspace(0,2*np.pi,61);q=np.random.default_rng(seed).uniform(0,6.28,2);R=nd.gaussian_filter1d(s.girth(y,A[:-1]),1.5,mode='wrap');R=np.r_[R,R[:1]]+r*.55+lift;C=np.c_[np.sin(A)*R,y+amp*np.sin(A*2+q[0])+.006*np.sin(A*5+q[1]),np.cos(A)*R-.005];s.SM.bead(C,r,mat,tone,s.pick('hips',61)*(1-up)+s.pick('spine_01',61)*up,9,True,twist=46,step=.022)
    def lock(s,C,R,tone,W,sides=6,flat=.62,uv=1.3,seed=0,mat='silk|hair'):      # one lock along C, R thick; W a weight for every point
        t=np.linspace(0,1,len(C));X,F,U,N=tube(C,R,sides,lambda q,b:.20*np.cos(b*3+q*7+seed),flat=flat);w=np.vstack([np.repeat(W,sides+1,0),W[:1],W[-1:]]);s.FG.put(mat,X,F,U*[.9,uv]+[seed*.37%1,0],w,np.clip(tone*(.72+.50*smooth(U[:,1:2],.0,.6)),0,1),N)
def boulder(r,n,seed,rough=.02,cuts=None,least=.60):      # an egg of rock broken flat on every side; r: half its size each way
    g=np.random.default_rng(seed);u=n_(g.normal(size=(n,3)));k=g.uniform(least,.95,n);nz=Noise(seed);r=np.array(r,float)
    def f(p):q=p/r;d=np.maximum(np.linalg.norm(q,axis=1)-1,(q@u.T-k).max(1));m=r.min();return d*m-rough*nz(p,5.,3)-rough*.35*nz(p+9,17.,2)
    return f
def rockpaint(V,F,N,tone,dirt=None,gap=.3,seed=1,k=.012):      # weathered stone: worn pale edges, dark cracks, lichen
    NZ=[Noise(seed*7+i) for i in range(4)];Sh=eased(np.clip(((V-eased(V,F,14))*N).sum(1)/k,-1.6,1.6),F,2);cr=Craze(V,gap,seed,.8);dirt=tone*.6 if dirt is None else dirt
    def look(p,n):
        fo=np.concatenate([share(Sh[:,None],q,V)[:,0] for q in np.array_split(p,8)]);a,b,c,e=NZ[0](p,2.2,3),NZ[1](p,7.,3),NZ[2](p,24.,2),NZ[3](p,80.,2);d=cr(p)[0];ck=np.exp(-(d/.005)**2)*smooth(a+.4*b,-.2,.8);st=NZ[1](np.c_[p[:,0]*.6,p[:,1]*5,p[:,2]*.6],2.,3)
        h=.0040*b+.0022*c+.0010*e+.0022*st-.006*ck;v=(1+.10*a+.11*b+.08*c+.07*e+.07*st)*(1+.38*np.clip(fo,0,1.4)-.42*np.clip(-fo,0,1.4))*(1-.55*ck);C=tone*v[:,None];m=smooth(NZ[2](p+5,6.,3)+.5*n[:,1],.9,1.6)[:,None]*.6;C=C*(1-m)+dirt*(1+.2*e)[:,None]*m;return np.clip(C,0,1),h,None
    return look
