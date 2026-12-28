# What the Watcher puts on at two and three stars (run by watcher.py, with everything it has made so far)
GOLD=STAR==3;PLATE=METAL;STORM=G_(70,130,220);FG.tex['storm']=dict(rough=.4,metal=0,glow=[.16,.50,1.0])
bi=lambda *n:[P.B.index(b) for b in n]
# ------------------------------------------------------------------ scale armour: rows of plates laid along level lines of his own body, each row over the one below
def rows(Q,h,levels,step,axis,off,size,tone,seed=0,keep=None,lift=.003):
    """h: a height for each corner of Q; axis(points) gives the angle to put a row in order; plates hang the way h falls"""
    F=Q.F;pts=[];nr=[];dn=[];ww=[];g=np.zeros((len(Q.V),3));e1,e2=Q.V[F[:,1]]-Q.V[F[:,0]],Q.V[F[:,2]]-Q.V[F[:,0]];fn=np.cross(e1,e2);A2=(fn*fn).sum(1)+1e-16;d1,d2=h[F[:,1]]-h[F[:,0]],h[F[:,2]]-h[F[:,0]];gr=(np.cross(e2,fn)*-d1[:,None]*-1+np.cross(fn,e1)*d2[:,None])/A2[:,None]
    for k in range(3):np.add.at(g,F[:,k],gr)
    for li,lv in enumerate(levels):
        c=h[F]>lv;s_=c.sum(1);f=F[(s_==1)|(s_==2)];X=[];N_=[];D_=[];W_=[]
        for a,b in ((0,1),(1,2),(2,0)):
            i,j=f[:,a],f[:,b];m=(h[i]>lv)!=(h[j]>lv);i,j=i[m],j[m];t=((lv-h[i])/(h[j]-h[i]))[:,None];mx=lambda A:A[i]*(1-t)+A[j]*t;X.append(mx(Q.V));N_.append(mx(Q.N));D_.append(mx(g));W_.append(mx(Q.W))
        if not X or not len(np.vstack(X)):continue
        X,N_,D_,W_=map(np.vstack,(X,N_,D_,W_));o=np.argsort(axis(X));X,N_,D_,W_=X[o],N_[o],D_[o],W_[o];X=np.vstack([X,X[:1]]);sg=np.linalg.norm(np.diff(X,axis=0),axis=1);k=np.r_[0,np.cumsum(np.where(sg>.045,0,sg))];n=int(k[-1]/step)
        if n<3:continue
        at_=(np.arange(n)+.5*(li%2))/n*k[-1];i=np.clip(np.searchsorted(k,at_)-1,0,len(X)-2);j=(i+1)%len(N_);t=((at_-k[i])/np.maximum(k[i+1]-k[i],1e-6))[:,None]*(sg[i]<=.045)[:,None];pts.append(X[i]*(1-t)+X[i+1]*t);nr.append(N_[i]*(1-t)+N_[j]*t);dn.append(-n_(D_[i]));ww.append(W_[i]*(1-t)+W_[j]*t)
    pts,nr,dn,ww=map(np.vstack,(pts,nr,dn,ww));nr=n_(nr)
    if keep is not None:m=keep(pts);pts,nr,dn,ww=pts[m],nr[m],dn[m],ww[m]
    SM.scales(pts+nr*off,nr,dn,ww,size,'metal|metal',tone,.10,lift,.085,seed,cols=5 if not GOLD else 4,rows=4);return len(pts)
B1=body.finer(1);st=B1.m['still'];ARMf=B1.W[:,[P.B.index(b) for b in P.B if b.startswith(('arm','fist','index','thumb')) and 'collar' not in b]].sum(1);Vb=B1.V
nb=len(V);B0=Surface(B1.V[:nb],body.F,P.W,still=st[:nb]);plain=lambda f:B0.cut(np.asarray(f)[:nb])      # plates that lie smooth need only the body's own corners
sj,ej={q:J[f'arm_{q}_01'] for q in 'LR'},{q:J[f'arm_{q}_02'] for q in 'LR'};wj={q:J[f'arm_{q}_03'] for q in 'LR'}
along=lambda X,q:(X-sj[q])@n_(ej[q]-sj[q]);side=np.where(Vb[:,0]>0,'L','R');HEADW=B1.W[:,bi('head','jaw')].sum(1);al_=np.where(Vb[:,0]>0,along(Vb,'L'),along(Vb,'R'));UPL=np.linalg.norm(ej['L']-sj['L'])
SLEEVE={2:.012,3:.235}[STAR];neckr=np.hypot(Vb[:,0]/.105,(Vb[:,2]-.018)/.098);neckline=np.where(Vb[:,1]>1.40,(neckr-1)*.09,.2)
low=ARM_=np.where(ARMf>.02,(SLEEVE-al_),.3);shirt=np.minimum(np.minimum(neckline,low),np.minimum(Vb[:,1]-1.075,(.30-HEADW)*.1));fl=np.abs(st[:,0])<.9
Q=B1.cut(shirt);Q.eased(4,.5);q0=shirt[:len(V)];Q_=body.cut(q0);SM.shell(Q_,'silk|leather',G_(96,40,28),.007,.005,6.)
# torso rows, then the sleeves
ar=lambda S_:S_.W[:,[P.B.index(b) for b in P.B if b.startswith(('arm','fist','index','thumb')) and 'collar' not in b]].sum(1)
Q.V=Q.V.copy();qa=ar(Q);tq=np.where(Q.V[:,0]>0,along(Q.V,'L'),along(Q.V,'R'));SW,SHT,ST=(.0540,.0560,.0360) if not GOLD else (.0560,.0580,.0380)
body_part=Q.part((tq<.035)|(qa<.30)) if GOLD else Q;nsc=rows(body_part,body_part.V[:,1],np.arange(1.088,1.53,ST)[::-1],SW*.93,lambda X:np.arctan2(X[:,0],X[:,2]+.02),.010,(SW,SHT),PLATE,1,keep=lambda X:~((np.hypot(X[:,0]/.110,(X[:,2]-.018)/.102)<1.30)&(X[:,1]>1.38)))
for q in 'LR':
    sg=1 if q=='L' else -1;S_=Q.part((Q.V[:,0]*sg>.10)&(tq>-.03));ax=n_(ej[q]-sj[q]);u=n_(np.cross(ax,[0,0,1.]));v=np.cross(ax,u);nsc+=0 if not GOLD else rows(S_,-along(S_.V,q),-np.arange(.005,SLEEVE-.012,ST),SW*.93,lambda X:np.arctan2((X-sj[q])@u,(X-sj[q])@v),.011,(SW,SHT),PLATE,3+sg)
if not GOLD:S_=Q.part((Q.V[:,0]<-.085)&(Q.N[:,1]>.50)&(Q.V[:,1]>1.36));ax=n_(ej['R']-sj['R']);nsc+=rows(S_,-along(S_.V,'R'),-np.arange(-.105,.004,ST*.9),SW*.93,lambda X:X[:,2],.011,(SW,SHT),PLATE,5)
print('scales',nsc,flush=True)
# a collar plate at the neck, and a bronze edge to each sleeve
col=np.minimum(np.minimum((neckr-.90)*.09,(1.72-neckr)*.09),np.where(ARMf<.25,.1,-.1));C_=plain(np.where((Vb[:,1]>1.36)&(HEADW<.35)&(np.abs(st[:,0])<.2),col,-.1));C_.eased(4,.6);C_.loops=[l for l in C_.loops if tidy(C_.V[l])[-1]>.2];SM.shell(C_,'metal|engraved',PLATE,.024,.010,5.,rim=.0062,rimtone=PLATE)
def nd_ease(Q,f,n=4):
    import scipy.sparse as sp;E=np.vstack([Q.F[:,[0,1]],Q.F[:,[1,2]],Q.F[:,[2,0]]]);M=sp.coo_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(len(Q.V),)*2).tocsr();M.data[:]=1;d=np.maximum(np.asarray(M.sum(1)).ravel(),1)
    for _ in range(n):f=.5*f+.5*(M@f)/d
    return f
# ------------------------------------------------------------------ forearm guards
def guardplate(bone0,bone1,a,b,off,open_=None,ribs=3,tone=PLATE):
    p0,p1=J[bone0],J[bone1];ax=n_(p1-p0);l=np.linalg.norm(p1-p0);near=(Vb-p0)-((Vb-p0)@ax)[:,None]*ax;t=((Vb-p0)@ax)/l;f=np.minimum(t-a,b-t)*l;f=np.where(np.linalg.norm(near,axis=1)<.12,f,-.1)
    if open_ is not None:f=np.minimum(f,open_-n_(near)@np.array([0,0,-1.])*.05)
    G=plain(f);G.eased(3,.6);SM.shell(G,'metal|engraved',tone,off,.010,5.,rim=.0062,rimtone=tone)
    for k in range(ribs):
        tt=a+(b-a)*(k+1)/(ribs+1);R_=plain(np.where(np.linalg.norm(near,axis=1)<.12,tt*l-t*l,-.1));R_.loops=[q for q in R_.loops if .12<tidy(R_.V[q])[-1]<.6]
        for q in R_.loops:SM.bead(R_.V[q]+R_.N[q]*(off+.001),.0036,'metal|metal',DARK if not GOLD else tone,R_.W[q],7)
for q in 'LR':
    guardplate(f'arm_{q}_02',f'arm_{q}_03',.22,.93,.017,ribs=0)
# ------------------------------------------------------------------ the skirt of plates: a short one at two stars, nearly to the hem at three
if True:
    nv,nu=KX.shape[:2];pts=[];nr=[];dn=[];SK=(.0540,.060)
    for r_ in range(9):
        i=int((.6+r_*(2.45 if GOLD else 2.5))/29*(nv-1)*1.0);i=min(i,nv-2);f_=(.6+r_*(2.45 if GOLD else 2.5))/29*(nv-1)-i;X=KX[i]*(1-f_)+KX[min(i+1,nv-1)]*f_;k=tidy(X);n=int(k[-1]/.0500);u_=np.interp((np.arange(n)+.5*(r_%2))/n*k[-1],k,np.arange(nu));a=np.clip(u_.astype(int),0,nu-1);th=np.arctan2(X[a,0],X[a,2])
        ok=np.full(n,r_<8) if GOLD else (r_<2.4+2.4*np.abs(np.sin(th))**2)
        a=a[ok];pts.append(X[a]);nr.append(n_(KN[i][a]*[1,0,1]));dn.append(n_(KX[min(i+3,nv-1)][a]-KX[max(i-1,0)][a]))
    pts,nr,dn=map(np.vstack,(pts,nr,dn));SM.scales(pts+nr*.009,nr,dn,kweights(pts),SK,'metal|metal',PLATE,.10,.003,.09,9,cols=4,rows=4)
if GOLD:lappet(.026,.20,G_(255,184,96),6)
# ------------------------------------------------------------------ the crest: a plume of red horsehair that rises from the helmet's tip and falls behind him
def plume(n,rad,tone):
    r=np.random.default_rng(8);k=tidy(PL);u0=k/k[-1];at_=lambda t:np.array([np.interp(t,u0,PL[:,i]) for i in range(3)]).T;prof=lambda t:rad*np.interp(t,[0,.06,.2,.5,.8,1],[.30,.62,1.,1.05,.85,.35]);R3=['crest_1','crest_2','crest_3']
    def wt(X):
        t=cKDTree(PL).query(X)[1]/(len(PL)-1);b=[cKDTree(PL).query(J[q])[1]/(len(PL)-1) for q in R3];w=np.zeros((len(X),len(P.B)));s1,s2,s0=smooth(t,b[1]-.10,b[1]+.10),smooth(t,b[2]-.10,b[2]+.10),smooth(t,b[0]-.05,b[0]+.05);w[:,P.B.index('head')]=1-s0;w[:,P.B.index(R3[0])]=s0*(1-s1);w[:,P.B.index(R3[1])]=s0*s1*(1-s2);w[:,P.B.index(R3[2])]=s0*s2;return w
    t=np.linspace(0,.93,24);X,F,U,N=tube(at_(t),prof(t)*.80,10,lambda q,a:.12*np.sin(a*5+q*9),flat=.95,u0=np.array([0,0,1.]));N0=N;FG.put('silk|hair',X,F,U*[3,3],wt(X),tone*.42,N)
    fr=frame(n_(np.gradient(PL,axis=0)),np.array([0,0,1.]))
    for i in range(n):
        a=i*2.39996;ti=r.uniform(.0,.34)**1.0;ln_=r.uniform(.55,.72);q=np.linspace(ti,min(1.03,ti+ln_),10);C=at_(np.minimum(q,1));j=np.clip((np.minimum(q,1)*(len(PL)-1)).astype(int),0,len(PL)-1);e1=np.array([fr[z][0] for z in j]);e2=np.array([fr[z][1] for z in j]);lay=r.uniform(.72,1.06);tw=a+.35*np.sin(q*5+i);C=C+(e1*np.cos(tw)[:,None]+e2*np.sin(tw)[:,None])*(prof(q)*lay*np.interp(np.arange(10),[0,1.5,7,9],[.45,1,1,1.12+.35*r.random()]))[:,None]
        C=C+np.array([0,-1.,0])*(np.maximum(q-1,0)*2.)[:,None];rr=r.uniform(.011,.018)*np.interp(np.arange(10),[0,2,6,9],[.7,1,.9,.08]);X,F,U,N=tube(C,rr,4,None,flat=.5);FG.put('silk|hair',X,F,U*[.6,1.6]+r.random(2),wt(X),tone*r.uniform(.70,1.35)*(.85+.3*U[:,1:2]),N)
plume(84 if GOLD else 76,.092 if GOLD else .082,G_(196,16,18))
# ------------------------------------------------------------------ the cloak: hung from his shoulders by the simulation, moved by four chains of four
CT=(CREAM,RED);cb=[(.735,.80,'steps'),(.81,.822,'solid'),(.832,.90,'diamonds'),(.91,.922,'solid'),(.93,.965,'dots'),(.972,.998,'solid')]
weave(FG.tag+'-cloak',1024,1024,cb,CT[0],CT[1],RED*.55,seed=6,tex=FG.tex,name='cloak',rep=26,border=[(0,.012,'solid'),(.020,.095,'vines'),(.102,.112,'solid')],wear=.55,fray=.003,size=640);FG.tex['cloak']['lift']=.10
def cloak(nU=54,nV=46,length=1.12):
    r=np.random.default_rng(2);u=np.linspace(0,1,nU);tr=B1.tree();xs=np.interp(u,[0,.10,.5,.9,1],[.205,.185,0,-.185,-.205] if GOLD else [.205,.185,.09,.0,-.10]);zs=np.interp(u,[0,.10,.25,.5,.75,.9,1],[.050,-.010,-.10,-.13,-.10,-.010,.050] if GOLD else [.075,.0,-.11,-.13,-.13,-.13,-.12]);top=[]
    for x,z in zip(xs,zs):
        h=tr.ray_cast((x,1.8,z),(0,-1,0),1.);y=h[0][1] if h[0] is not None else 1.40;top.append([x,min(y,1.50),z])
    top=nd.gaussian_filter1d(np.array(top),2.2,axis=0,mode='nearest')
    for i,p in enumerate(top):q=tr.find_nearest(tuple(p));c,no=np.array(q[0]),np.array(q[1]);top[i]=c+no*(.036 if GOLD else .030)
    top=nd.gaussian_filter1d(top,1.5,axis=0,mode='nearest');X=[]
    for v in np.linspace(0,1,nV):
        d=v*length;fold=np.sin(u*2*np.pi*5.5+.6*np.sin(u*9))*.030*smooth(v,.02,.4);p=top.copy();p[:,1]-=np.maximum(0,d-.05)*.985;bk=smooth(v,0,.12);p[:,2]=p[:,2]*(1-bk)+np.minimum(p[:,2],-.17-.05*v)*bk-.02*bk+fold;p[:,0]=p[:,0]*(1+(.80 if GOLD else .55)*v)+(0 if GOLD else .075*v);X.append(p)
    X=np.array(X).reshape(-1,3);F=np.array([q for i in range(nV-1) for j in range(nU-1) for q in ((i*nU+j,i*nU+nU+j,i*nU+j+1),(i*nU+j+1,i*nU+nU+j,i*nU+nU+1+j))]);vc=np.repeat(np.linspace(0,1,nV),nU);uc=np.tile(u,nV);cf=body.F[V[body.F][:,:,1].max(1)<1.62];k=kilt_shell=np.array([1.]);col_=V+body.N*.028;X0=X.copy();X=drape(X,F,(vc<.03)*1.,[(col_,cf)],frames=30,thick=.008,stiff=8.);kb=(.62*smooth(vc,.08,.45))[:,None];X=X*(1-kb)+X0*kb;N=normals(X,F)
    if N[:,2].sum()>0:F=F[:,::-1];N=-N
    W=np.zeros((len(X),len(P.B)));bx=np.array([[J[f'cloak_{i}_{q}'] for q in (1,2,3,4)] for i in range(4)]);xt=np.interp(uc,[.0,.12,.38,.62,.88,1],[0,0,1,2,3,3]) if GOLD else np.interp(uc,[0,.15,.6,1],[0,0,1,1.8]);i0=np.clip(np.floor(xt).astype(int),0,2);t=xt-i0;t=t*t*(3-2*t);hy=X[:,1];ys=bx[0,:,1]
    for i,wt in ((i0,1-t),(i0+1,t)):
        for q in range(4):
            hi=1 if q==0 else smooth(-hy,-(ys[q]+.07),-(ys[q]-.07));lo=0 if q==3 else smooth(-hy,-(ys[q+1]+.07),-(ys[q+1]-.07));W[np.arange(len(X)),[P.B.index(f'cloak_{z}_{q+1}') for z in i]]+=wt*hi*(1-lo)
    tw=smooth(vc,.02,.14);near=tr.find_nearest;Wt=np.zeros_like(W);kd=cKDTree(V[np.unique(body.F)]);Wt=P.W[np.unique(body.F)][kd.query(X)[1]];Wt=np.c_[Wt,np.zeros((len(X),W.shape[1]-Wt.shape[1]))] if Wt.shape[1]<W.shape[1] else Wt;W=W*tw[:,None]+Wt*(1-tw[:,None]);FG.put('silk|cloak',X,F,np.c_[uc,vc],W,np.ones(3),N);FG.put('silk|leather',X-N*.005,F[:,::-1],np.c_[uc*3,vc*3],W,RED*.62 if GOLD else CREAM*.62,-N);hemfringe(X.reshape(nV,nU,3),W,.075,CORD,3,1)
    g=X.reshape(nV,nU,3);w=W.reshape(nV,nU,-1);n=N.reshape(nV,nU,3);SM.bead(g[0]+n[0]*.004,.011,'silk|leather',CT[0]*.85,w[0],9,False,twist=0);return g,w,n
CG,CW,CN=cloak()
brooch=lambda at,no,wt,r=.03:sunburst(np.asarray(at),no,wt,r)
fa=B1.tree().find_nearest((.135,1.445,.12));fa=np.array(fa[0]);fn_=n_(np.array([.25,.55,.8]));wl=np.repeat(((FG.bone('spine_03',1)*.6+FG.bone('arm_L_collar',1)*.4)),1,0)
def roll(a,b,mid,r=.017,n=22,tone=CT[0]):   # the gathered edge of the cloak, brought forward to its pin
    C=[]
    for t in np.linspace(0,1,n):
        p=(1-t)**2*np.array(a)+2*t*(1-t)*np.array(mid)+t*t*np.array(b);q=B1.tree().find_nearest(tuple(p));c,no=np.array(q[0]),np.array(q[1]);s_=(p-c)@no;C.append(p+no*max(0,.036-s_))
    C=np.array(C);kd=cKDTree(V[np.unique(body.F)]);X,F,U,N=tube(C,r*np.interp(np.linspace(0,1,n),[0,.2,.8,1],[.8,1.1,1.,.6]),12,lambda q,a:.16*np.cos(a*4+q*5));FG.put('silk|leather',X,F,U*[2,3],P.W[np.unique(body.F)][kd.query(X)[1]],tone*.92,N);return C
wn=lambda p:P.W[[np.unique(body.F)[cKDTree(V[np.unique(body.F)]).query(p)[1]]]]
# the cloth gathered over each shoulder and pinned with a sun
weave(FG.tag+'-mantle',512,512,[(0,.999,'sparse')],CREAM,RED,RED*.55,seed=9,tex=FG.tex,name='mantle',wear=.5,fray=0.,size=256);FG.tex['mantle'].pop('mask',None)
for sg in (1,-1) if GOLD else (1,):
    X=Vb*[sg,1,1];al=np.where(Vb[:,0]*sg>0,al_,-1);z=X[:,2];f=np.minimum(np.minimum(X[:,0]-(.088+.10*np.maximum(z,0)),.055-al-.25*np.maximum(z-.02,0)),X[:,1]-(1.375+.22*np.maximum(z,0)));f=np.where((X[:,0]>.05)&(HEADW<.3)&(X[:,1]>1.30),f,-.1)
    K=B1.cut(nd_ease(B1,f));K.eased(4,.6);fo=np.sin((K.V[:,0]*sg*150+K.V[:,1]*60)+2*np.sin(K.V[:,2]*22));SM.shell(K,'silk|mantle',np.ones(3),.044+.010*fo,.016,1.5,rim=.0100,rimmat='silk|leather',rimtone=CREAM*.8)
    q=B1.tree().find_nearest((sg*.118,1.425,.16));p=np.array(q[0]);no=np.array(q[1]);brooch(p+no*.048,n_(no+[0,.1,.5]),wn(p),.054 if GOLD else .060)
# ------------------------------------------------------------------ in his left hand at two stars: the curved sword
def ribbon(x,y,pts,wid):
    pts=np.array(pts);o=np.full_like(x,9.)
    for a,b,wa,wb in zip(pts[:-1],pts[1:],wid[:-1],wid[1:]):
        d=b-a;t=np.clip(((x-a[0])*d[0]+(y-a[1])*d[1])/(d@d),0,1);o=np.minimum(o,np.hypot(x-a[0]-d[0]*t,y-a[1]-d[1]*t)-(wa+(wb-wa)*t))
    return o
if not GOLD:
    at2=HL['at'];gx,fx=HL['g'],HL['f'];sx=bez([(0,.10),(0,.20),(.005,.27)],8);cv=np.array([[.085+.125*np.cos(a),.375+.135*np.sin(a)] for a in np.linspace(np.pi*1.22,np.pi*.18,26)]) if False else None
    line=np.vstack([bez([(0,.05),(0,.16),(.0,.24)],8),bez([(.002,.25),(.050,.34),(.105,.45),(.110,.58),(.040,.72)],26)]);wd=np.r_[np.full(8,.030),np.interp(np.linspace(0,1,26),[0,.1,.4,.75,1],[.032,.038,.050,.046,.002])]
    pl=lambda p:at2+p[:,0:1]*fx+p[:,1:2]*gx+p[:,2:3]*np.cross(fx,gx);SM.flat(lambda x,y:ribbon(x,y,line,wd),(-.09,.04,.22,.76),.0068,.0110,.55,pl,'metal|metal','sword',METAL*1.04,edge=.011,edgetone=G_(255,232,190));SM.tube(at2+np.linspace(-.075,.060,16)[:,None]*gx,np.interp(np.linspace(0,1,16),[0,.15,.5,.9,1],[.024,.020,.019,.020,.024]),'silk|leather','sword',LEATHER,12,uv=(1,2))
    SM.lathe([(-.012,.012),(-.008,.021),(.0,.024),(.008,.019),(.014,.012)],at2+gx*.064,gx,'metal|metal','sword',METAL,18);SM.lathe([(-.022,0),(-.016,.016),(-.004,.023),(.008,.018),(.012,.013)],at2-gx*.078,gx,'metal|metal','sword',METAL,18)
# ------------------------------------------------------------------ three stars: the axe whose blade comes out of a lion's open mouth
if GOLD:
    from skimage.measure import marching_cubes;import fast_simplification as fs,beast
    shaft(-.21,SH,.0185);top=SH+.005;o_=at+axg*top;lt=np.cross(axg,axf)
    def lionhead(fw,size,n,tuck):    # the Lion's own carved head, cast small in bronze: roaring, with its mane swept back
        g=[np.arange(a,b,.0088) for a,b in ((-.34,.34),(.88,1.62),(.40,1.20))];q=np.stack(np.meshgrid(*g,indexing='ij'),-1).astype('f4');d=beast.join(beast.head(q),beast.jaw(q),.012);x,y,z=np.abs(q[...,0]),q[...,1],q[...,2];an=np.arctan2(y-1.22,x);m_=beast.ell(q,(0,1.215,.60),(.235,.275,.165))+.013*np.sin(an*13+z*16)+.006*np.sin(an*29-z*30);m_=np.maximum(m_,z-.84);d=beast.join(d,m_,.020)
        for a,b,r,_ in beast.teeth():d=np.minimum(d,beast.cap(q,a,b,r,r*.25))
        for c in beast.eyes(None)[0]:d=np.minimum(d,beast.ell(q,tuple(c),(.030,.026,.026)))
        d=np.maximum(d,.47-z);v,f,_,_=marching_cubes(d,0,spacing=(.0088,)*3);v+=[k[0] for k in g];v,f=fs.simplify(v.astype('f4'),f.astype('i4'),target_count=n);v=(v-[0,1.17,.56])*size;B_=np.stack([np.cross(axg,fw),axg,fw],1);X=v@B_.T+o_+fw*tuck;f=orient(X,f);FG.put('metal|metal',X,f,v[:,:2]*6,'axe',PLATE*1.06)
    lionhead(axf,.53,5600,.014);lionhead(-axf,.41,3400,.006)
    # the blade: a great crescent, its cutting edge full of storm light
    cr=lambda x,y:np.maximum(np.maximum(np.hypot(x-.085,y+.016)-.190,-(np.hypot(x-.010,y+.016)-.160)),-(x-.060));nk=lambda x,y:np.maximum(np.abs(y+.016)-(.012+.25*np.maximum(x-.09,0)),np.maximum(x-.17,.055-x));bl=lambda x,y:join_(cr(x,y),nk(x,y),.014);pl=lambda p:o_+(p:=p*[1.34,1.34,1.7])[:,0:1]*axf+p[:,1:2]*axg+p[:,2:3]*np.cross(axf,axg);SM.flat(bl,(.02,-.23,.29,.20),.0072,.0070,.6,pl,'metal|engraved','axe',PLATE,edge=.018,edgetone=G_(255,246,226))
    aa=np.linspace(-1.32,1.32,60);E_=np.c_[.085+.190*np.cos(aa),-.016+.190*np.sin(aa),0*aa];SM.bead(pl(E_),.0085,'silk|storm',STORM,pick('axe',60),5,False);
# ------------------------------------------------------------------ three stars: the gate he guards, broken in two, standing from his back
if GOLD:
    exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'watcher_gate.py')).read())
