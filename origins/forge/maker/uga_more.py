# ------------------------------------------------------------------ feet, tail, dress, arms and storm. Run inside ugallu.py
SH=Shim(P,STAR);lg=SH.S['leg'];f0=np.array(lg['foot']);tk=lg['toe'];HORN={1:G_(178,102,54),2:G_(166,108,54),3:G_(160,112,62)}[STAR];ay=lg['ankle'][1]
fv,ff=bd.mesh(SH.foot,(-.06,-.01,-.26),(.52,.36,.42),.0062,{1:4200,2:5000,3:5400}[STAR]);W=np.zeros((len(fv),len(B)));lo=smooth(-fv[:,1],-.14,-.07);fr=smooth(fv[:,2]-f0[2],.04,.12)*lo;W[:,IX('leg_L_02')]=1-lo;W[:,IX('leg_L_03')]=lo-fr;W[:,IX('toe_L')]=fr
def pf(p,n,b,g):
    r=np.hypot(p[:,0]-f0[0],p[:,2]-f0[2]);sh=p[:,1]>.105;s=np.where(sh,p[:,1]/.029,r/.027);u=np.abs(s%1-.5)*2;front=np.where(sh,smooth(n[:,2],-1.2,-.3),smooth(n[:,1],.0,.45))*smooth(ay-.02-p[:,1],0,.09);gr=smooth(u,.66,1.)*front;a=np.arctan2(n[:,0],n[:,2]);sp=np.exp(-((np.abs((a*2.2/np.pi*3+.5*np.floor(s))%1-.5)-.5)/.10)**2)*sh*front*.5;gr=np.maximum(gr,sp);c=HORN*(1+.10*z1(p,14,3)+.06*z2(p,60))[:,None];up=smooth(p[:,1],ay-.13,ay-.01)[:,None];c=c*(1-up)+SKIN*.92*up;c=c*(1-.60*gr)[:,None]+G_(236,190,124)*(.07*np.clip(b,0,1.5)*(1-up[:,0]))[:,None]
    if k3:k=(.62*smooth(z1(p,6),-.3,.8))[:,None];c=c*(1-k*.4)+STEEL*k*.4
    return c,.0036*np.sqrt(np.clip(1-u**2,0,1))*front+.0006*z3(p,90),.60+0*u,0*u
V_,F_,U2=bd.skin(FG,[(fv,ff,W,0)],'leg',1024,448,384,pf);W_=FG.p['silk|leg'][0][4];mv,mf,_=bd.mirror(V_,F_);SW=[IX(n.replace('_L','_R',1)) if '_L' in n else IX(n.replace('_R','_L',1)) if '_R' in n else i for i,n in enumerate(B)];SW=[s if s<len(B) else i for i,s in enumerate(SW)];FG.put('silk|leg',mv,mf,U2,W_[:,SW])
FG.tex['claw']=dict(c=tg+'plain-c.png',rough=.32,metal=0,size=8)
for m,q_ in ((1,'L'),(-1,'R')):
    z=np.array([m,1,1.])
    for i,(pts,r) in enumerate(SH.toes()):e=np.array(pts[-1]);d=n_((e-np.array(pts[-2]))*[1,0,1]);t=np.linspace(0,1,9);k=tk;L_=.090*k;Cn=e+d*(L_*np.sin(t*1.25)*.86-.012*k)[:,None]+np.array([0,1.,0])*(.024*k*np.sin(t*2.5)-.040*k*t**1.8)[:,None];Cn[:,1]=np.maximum(Cn[:,1],.004);X,Fc,U3,Nc=tube(Cn,r*.86*(1-t)**.72+.0006,8,None,1.1);FG.put('hide|claw',X*z,Fc if m>0 else Fc[:,::-1],U3,f'leg_{q_}_03' if i==3 else f'toe_{q_}',G_(70,48,36)*(.7+.9*t[np.minimum(np.arange(len(X))//9,8)])[:,None],Nc*z)
now('feet')
# the tail, and its tuft
TP=tailpath(STAR);TC=curve([tuple(p) for p in TP],41);tb=np.linspace(0,1,41);bw=np.zeros((41,len(B)));u=np.interp(tb,np.linspace(0,1,6),np.arange(6.))
for i,x in enumerate(u):x=np.clip(x-.35,0,4);k=int(min(x,3));f=x-k;f=f*f*(3-2*f);bw[i,IX(f'tail_{k+1}')]+=1-f;bw[i,IX(f'tail_{k+2}')]+=f
TT=SKIN*.92 if not k3 else SKIN*.7+STEEL*.2;X,F,U,N=tube(TC,np.interp(tb,[0,.1,.6,1],[.040,.030,.021,.018])*1.15,9);n9=np.minimum(np.arange(len(X))//10,40);n9[-2:]=[0,40];FG.put(MN,X,F,U*[1,1.5],bw[n9],TT,N);tt=bvh(X,F)
for i in range(26):      # the tuft
    a=i*2.4;j=int(29+11*((i%8)/7));d=n_(TC[min(j+1,40)]-TC[j-1]);e=n_(np.cross(d,[0,0,1.]));n=e*np.cos(a)+np.cross(d,e)*np.sin(a);hair(TC[j]+n*.016,n,d+n*.30,.20*rng.uniform(.8,1.15),.062,(0,.06,0),.0,.04,6,a,0.,.85,bw[j],.35)
now('tail')
# ------------------------------------------------------------------ the skirt
def cloth(r,g):n=512;t=threads(n,n,a=2.2,b=2.6);return (.86+.07*t+.05*g(2)+.06*g(26))[...,None]*np.array([1,.98,.95]),1.2*t+g(24)*2.6+.6*g(1.3)
clay.tile(tg+'cloth',FG.tex,cloth,size=384,rough=.88,bump=.26);FG.tex['cloth']=FG.tex.pop(tg+'cloth');FG.tex['cloth'].update(q=80,nq=80);CL='hide|cloth';CT=Cut(FG,B,TRUNK);WOOL=G_(132,102,70) if k1 else G_(158,114,66)
def kiltw(G):
    X=G.reshape(-1,3);a=np.arctan2(X[:,0],X[:,2])%(2*np.pi);f=a/(2*np.pi)*KN;i=np.floor(f).astype(int);t=f-i;t=t*t*(3-2*t);k=smooth(-X[:,1],-1.0,-.84);W=np.zeros((len(X),len(B)));W[:,IX('hips')]=1-k;W[np.arange(len(X)),[IX(f'kilt_{z}') for z in i%KN]]+=k*(1-t);W[np.arange(len(X)),[IX(f'kilt_{z}') for z in (i+1)%KN]]+=k*t;return W.reshape(*G.shape[:2],-1)
def folds(n,seed):r=np.random.default_rng(seed);w=np.r_[0,np.cumsum(r.uniform(.6,1.5,n))];w/=w[-1];h=r.uniform(.5,1.1,n);return lambda u:(lambda i:np.abs(np.sin(np.pi*(u-w[i])/(w[i+1]-w[i])))**.7*h[i])(np.clip(np.searchsorted(w,u,'right')-1,0,n-1))
def wrap(t0,t1,hem,off,seed,nf,nu=84,nv=16,flare=.055,tone=1.,top=1.06):      # one length of cloth round him from angle t0 to t1; hem(u): how low it hangs
    u=np.linspace(0,1,nu);th=t0+(t1-t0)*u;fo=folds(nf,seed)(u);v=np.linspace(0,1,nv)[:,None];y=top-(top-hem(u))*v;s_=np.clip((1.0-y)/.4,0,1);G=CT.at(th,np.maximum(y,.62),off+flare*s_+.030*(fo-.4)*smooth(s_,.05,.8));G[...,1]=y;W=kiltw(G);N=CT.sheet(G,W,CL,WOOL*tone*(.74+.40*fo*smooth(s_,.0,.6))[...,None],lining=WOOL*.42,out=G*[1,0,1],uv=3.2,th=.008);return G,W,N
def fringe(G,W,N,n,L_,tone):      # thick twisted threads along a hem
    nu=G.shape[1];run_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(G[-1],axis=0),axis=1))]
    for i in range(n):
        x=np.interp((i+.5)/n*run_[-1],run_,np.arange(nu));k=int(min(x,nu-2));f=x-k;p=G[-1,k]*(1-f)+G[-1,k+1]*f;o=n_(N[-1,k]*[1,0,1]);l=L_*rng.uniform(.85,1.12);t=np.linspace(0,1,5);C_=p+o*.006+np.array([0,.012,0])+np.array([0,-1.,0])*(l*t)[:,None]+o*(.012*t)[:,None]+rng.normal(size=3)*.004*t[:,None];X,F,U,Nn=tube(C_,np.array([.0062,.0080,.0072,.0078,.0040]),5,cap=False);FG.put(CL,X,F,U*[.3,.6]+rng.random(2),W[-1,k],tone*(.72+.45*U[:,1:2])*rng.uniform(.88,1.1),Nn)
if k1:
    hem=lambda u:.70-.115*smooth(u,.35,.85)+.012*np.sin(u*23)+.010*np.sin(u*57)      # torn off short, and lower on one side
    G,W,N=wrap(-.55,2*np.pi-.55,hem,.018,3,15);G,W,N=wrap(.35,-1.75,lambda u:.645+.14*u**1.5+.012*np.sin(u*31),.036,5,5,nu=40,tone=.95)
    th=np.linspace(0,2*np.pi,61)
    for y,r in ((1.045,.0125),(1.022,.0115)):C_=CT.at(th,y+.006*np.sin(th*2),.040);SM.tube(C_,np.full(61,r),CL,'hips',G_(150,120,82),7,lambda q,a:.22*np.sin(a*2+q*150),uv=(1,14))
    p=CT.at(.62,1.03,.045)
    for s_ in (1,-1):SM.tube(bez([p,p+[.02*s_,-.05,.03],p+[.035*s_+.01,-.15,.03]],9),np.full(9,.0095),CL,'hips',G_(150,120,82),6)
else:
    st=lambda u:np.sin(np.pi*np.clip(u,0,1));G,W,N=wrap(.30,2*np.pi-.30,lambda u:.735-.085*st(u)**.6,.020,3,19,nu=104);fringe(G,W,N,78,.075,WOOL*1.12)
    for a0,a1,sd in ((-.06,2.3,5),(.06,-2.3,6)):      # two lengths crossed over in front, their hems rising to the middle
        G,W,N=wrap(a0,a1,lambda u:.835-.125*smooth(u,0,.45)-.0*u,.040,sd,8,nu=52,nv=14,tone=1.05);fringe(G,W,N,34,.070,WOOL*1.2)
    # the cloth in the middle: woven bands, a fringe, a cord at each side
    def panel(h=512,w=192):
        y,x=np.mgrid[0:h,0:w];X=(x+.5)/w*2-1;Y=(y+.5)/h;u=lambda d,q:np.clip(1-(d/q)**2,0,1)**.5;H=np.maximum(u(np.abs(np.abs(X)-.90),.06),u(np.abs(np.abs(X)-.74),.04));t=threads(h,w,a=2.2,b=2.6)
        for yy in (.70,.73,.90,.93):H=np.maximum(H,u(np.abs(Y-yy)*h/w*2,.05)*(np.abs(X)<.74))
        a=((X/.74*2.5+.5)%1-.5)*2;b=(Y-.815)/.075;H=np.maximum(H,(np.abs(b)<1)*(np.abs(X)<.72)*np.maximum(u(np.abs(np.abs(a)+np.abs(b)-.80),.16),u(np.hypot(a,b),.30)));zg=np.abs(((Y*14)%1)*2-1)*.30;H=np.maximum(H,(Y<.68)*u(np.abs(np.abs(X)-.18-zg),.07)*.9);k=smooth(H,.1,.5)[...,None];c=WOOL*1.08*(.88+.07*t)[...,None]*(1-k)+BRONZE*1.22*(.55+.5*H)[...,None]*k;relief(tg+'panel',c,H*4+.8*t,.35,FG.tex,'panel',rough=.72,metal=0,size=384,bumps=384)
    panel();nv,nu=22,11;u=np.linspace(-1,1,nu);v=np.linspace(0,1,nv)[:,None];y=1.05-.52*v;hw=.078+.012*v;R=CT.at(0,np.maximum(y,.7),.066+.085*np.clip((1.0-y)/.4,0,1.2))[...,2];G=np.stack([u*hw,np.broadcast_to(y,(nv,nu)),R-.03*u**2+.006*np.cos(u*7)*v],-1);W=np.zeros((nv,nu,len(B)));k=np.broadcast_to(smooth(v,.05,.30),(nv,nu));W[...,IX('panel')]=k;W[...,IX('hips')]=1-k;N=gnormal(G);N=N if N[...,2].sum()>0 else -N;f=lambda A:A.reshape(-1,A.shape[-1]);F=grid(nv,nu);X=f(G);F=F if np.cross(X[F[0,1]]-X[F[0,0]],X[F[0,2]]-X[F[0,0]])[2]>0 else F[:,::-1];UV=np.stack(np.broadcast_arrays((u+1)/2*.98+.01,v*.995),-1);FG.put('hide|panel',X,F,f(UV),f(W),None,f(N));FG.put(CL,X-f(N)*.010,F[:,::-1],f(UV)*2,f(W),WOOL*.45,-f(N))
    for q_ in (0,-1):CT.cord(G[:,q_],.0085,CL,WOOL*1.15,W[:,q_])
    fringe(G,W,N,13,.085,WOOL*1.2)
def metal(r,g):s=smooth(g(16),.3,1.6);return (.90+.05*g(3)-.16*s+.03*g(1))[...,None]*np.array([1,.96,.90]),g(2)*.5+g(9)*1.2
clay.tile(tg+'metal',FG.tex,metal,n=256,size=256,rough=.32,bump=.25);FG.tex['metal']=FG.tex.pop(tg+'metal');FG.tex['metal'].update(metal=.55);MT='silk|metal'
if not k1:      # the wide belt of bronze and hide, and the disc on it
    nv,nu=9,73;th=np.linspace(-np.pi,np.pi,nu);v=np.linspace(0,1,nv)[:,None];G=CT.at(th,1.135-.135*v,.044+.012*np.sin(np.pi*v));W=np.zeros((nv,nu,len(B)));W[...,IX('hips')]=.65+.35*np.broadcast_to(v,(nv,nu));W[...,IX('spine_01')]=1-W[...,IX('hips')];N=CT.sheet(G,W,MT,BRONZE*.78,lining=LEATHER*.4,out=G*[1,0,1],uv=5,th=.012)
    for i,r in ((0,.0125),(-1,.0125),(2,.0055),(-3,.0055)):CT.cord(G[i]+N[i]*.003,r,MT,BRONZE*1.1,W[i],7)
    for i in range(18):a=(i+.5)/18*2*np.pi;p=CT.at(a,1.0675,.056);o=n_(p*[1,0,1]);(abs(np.angle(np.exp(1j*a)))>.40) and SM.lathe([(0,.017),(.006,.016),(.012,.009),(.014,0)],p,o,MT,'hips',BRONZE*1.2,9)
    p=CT.at(0,1.0675,.052);SM.lathe([(0,.062),(.014,.062),(.020,.056),(.014,.048),(.014,.034),(.024,.028),(.030,.014),(.032,0)],p,[0,0,1],MT,'hips',BRONZE*1.18,28)
    for i in range(12):a=i/12*2*np.pi;c=p+np.array([np.cos(a)*.041,np.sin(a)*.041,.014]);vb,fb=boss(.0062,24,.8);FG.put(MT,vb+c,fb,vb[:,:2]*9,'hips',BRONZE*1.3)
now('dress')
# ------------------------------------------------------------------ what he holds
def blade(o,ax,face,L_,w,mat,tone,W,th=.013,rows=12):      # a leaf of bronze with a ridge down the middle, sharp at both edges
    ax=n_(ax);face=n_(face-ax*(face@ax));lat=np.cross(face,ax);t=np.linspace(0,1,rows);wd=w*np.where(t<.62,.86+.14*np.sin(t/.62*np.pi*1.25+.2),0)+w*np.where(t>=.62,np.clip(1-np.maximum((t-.62)/.38,0)**1.6,0,1)*.88,0)
    for sg in (1,-1):
        xs=np.array([-1,-.42,-.16,0,.16,.42,1.]);zs=np.array([0,.55,.62,1.,.62,.55,0]);X=o+ax*(L_*t)[:,None,None]+lat*(wd[:,None]*xs)[...,None]+face*(sg*th*zs*(1-.7*t[:,None]**2)*(wd[:,None]>1e-4))[...,None];F=grid(rows,7);Q=X.reshape(-1,3);fn=np.cross(Q[F[:,1]]-Q[F[:,0]],Q[F[:,2]]-Q[F[:,0]]);F=F[:,::-1] if (fn@(face*sg)).sum()<0 else F;c=np.broadcast_to(np.array([1.35,1.0,.78,1.15,.78,1.0,1.35])[None,:,None],(rows,7,1)).reshape(-1,1);X_=Q[F].reshape(-1,3);FG.put(mat,X_,np.arange(len(X_)).reshape(-1,3),np.stack([X_@lat,X_@ax],1)*4,W,(tone*c)[F].reshape(-1,3))
FG.tex['spark']=dict(unlit=1,rough=1,metal=0);SK='hide|spark';GLOW=G_(255,190,104)
def zig(a,b,n,amp,seed):r=np.random.default_rng(seed);d=b-a;l=np.linalg.norm(d);e=n_(np.cross(d,[.1,.2,1.]));g=n_(np.cross(d,e));t=np.linspace(0,1,n);k=np.sin(np.pi*t)**.5;s=np.where(np.arange(n)%2,1,-1)*r.uniform(.4,1.,n);return a+d*t[:,None]+e*(s*amp*l*k)[:,None]+g*(r.normal(size=n)*amp*.5*l*k)[:,None]
def strike(C_,R,W,sides=4):      # white hot, inside a thin warm skin of which only the far wall is drawn, so it shows as a rim of light
    X,F,U,N=tube(C_,R,sides);FG.put(SK,X,F,U,W,G_(255,250,232),N);X,F,U,N=tube(C_,R*1.30+.0009*(R>.0012),sides);FG.put(SK,X,F[:,::-1],U,W,GLOW,-N)
def bolt(C_,r0,r1,W,seed,forks=3,fl=.16,tone=None):
    r=np.random.default_rng(seed);n=len(C_);k=np.linspace(0,1,n);strike(C_,(r0+(r1-r0)*k**.8)*(1+.35*np.sin(np.arange(n)*2.1+seed)*(1-k)),W,5 if r0>.012 else 4)
    for q in range(forks):
        i=int(r.integers(1,n-1));d=n_(C_[min(i+1,n-1)]-C_[i]);o=n_(r.normal(size=3)*[1,1,.5]);e=n_(d*.9+o);Q=zig(C_[i],C_[i]+e*fl*r.uniform(.6,1.3),6,.13,seed*7+q);strike(Q,np.linspace((r0+(r1-r0)*k[i])*.55,.0006,6),W,3)
def held(S_):h=M0.hand[S_];g=n_(h['g']);return h['at'],g,n_(h['f']-g*(h['f']@g))
def dagger(S_,k,L_,w):
    o,g,f=held(S_);bn=f'arm_{S_}_03';SM.lathe(np.array([(-.080,.0),(-.078,.022),(-.066,.027),(-.054,.020),(-.048,.0150),(-.02,.0170),(.02,.0160),(.048,.0150)])*[k,k*.95],o,g,CL if k1 else MT,bn,G_(110,74,44),12)
    for i in range(6):t=np.linspace(0,2*np.pi,13);e=n_(np.cross(g,f));SM.tube(o+g*(-.040+.016*i)*k+.0168*k*(np.cos(t)[:,None]*f+np.sin(t)[:,None]*e),np.full(13,.0038*k),MT,bn,BRONZE*.8,5)
    t=np.linspace(-1,1,9);SM.tube(o+g*(.054*k+.012*k*np.abs(t)**2)[:,None]+f*(t*.052*k)[:,None],.0125*k*(1-.35*np.abs(t)),MT,bn,BRONZE*1.05,8);blade(o+g*.056*k,g,np.cross(g,f),L_,w,MT,(G_(196,140,96) if k1 else G_(214,160,92)),bn,.012*k)
if k1:dagger('L',1.05,.36,.034)
if k2:
    dagger('R',1.30,.56,.050);o,g,f=held('L');bn='arm_L_03';a,b=o-g*.17,o+g*.46;SM.tube(np.array([a+(b-a)*t for t in np.linspace(0,1,14)]),np.interp(np.linspace(0,1,14),[0,.06,.1,.9,1],[.026,.028,.0185,.0205,.024]),MT,bn,G_(120,78,44),10)
    for x in (-.14,-.09,.09,.13,.34,.385):t=np.linspace(0,2*np.pi,17);e=n_(np.cross(g,f));SM.tube(o+g*x+.0215*(np.cos(t)[:,None]*f+np.sin(t)[:,None]*e),np.full(17,.0066),MT,bn,BRONZE*1.1,6)
    c=o+g*.535;vb,fb=boss(.098,560,1.);FG.put(MT,vb+c,fb,np.c_[np.arctan2(vb[:,0],vb[:,2])/np.pi*2,vb[:,1]*8],bn,BRONZE*.92);t=np.linspace(0,2*np.pi,33);e=n_(np.cross(g,f))
    for a_,b_ in ((f,e),(f,g),(e,g)):SM.tube(c+.0985*(np.cos(t)[:,None]*a_+np.sin(t)[:,None]*b_),np.full(33,.0075),MT,bn,BRONZE*1.12,6)
    for i in range(26):y=1-(i+.5)/26*2;h_=np.sqrt(1-y*y);a_=i*2.39996;d=np.array([h_*np.cos(a_),y,h_*np.sin(a_)]);X,F,U,N=tube(c+d*np.array([.088,.100,.118,.140])[:,None],np.array([.019,.016,.009,.0008]),7);FG.put(MT,X,F,U,bn,BRONZE*(.9+.5*U[:,1:2]),N)
if k3:exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'uga_storm.py')).read())
now('arms')
