# What the Ginnaye wear and carry (run by ginnaye.py). Everything is made to measure on one man at rest; ginnaye_rank.py sets the men side by side.
HK=P.head;TU=2*np.pi;HC=P.hd([0,P.eye[1]+.045,.040]);TW=2*np.pi;BB=Surface(V,F_,P.W)
crest=lambda x,p=1.:(1-np.abs(np.sin(x*.5)))**p      # a fold of thin cloth: a narrow sharp ridge between wide hollows
def sheet(mat,X,U,W,C,out,closed=False,G=None):      # a surface given as rows of points; out: a point or points it looks away from
    nv,nu=X.shape[:2];F=np.array([q for i in range(nv-1) for j in range(nu-1) for q in ((i*nu+j,i*nu+j+1,i*nu+nu+j),(i*nu+j+1,i*nu+nu+j+1,i*nu+nu+j))]);x=X.reshape(-1,3);N=normals(x,F)
    if (N*(x-np.asarray(out).reshape(-1,3))).sum()<0:F=F[:,::-1];N=-N
    if closed:N=N.reshape(nv,nu,3);N[:,0]=N[:,-1]=n_(N[:,0]+N[:,-1]);N=N.reshape(-1,3)
    (G or FG).put(mat,x,F,U.reshape(-1,2),W.reshape(-1,W.shape[-1]) if W.ndim>1 else W,np.asarray(C).reshape(-1,3) if np.ndim(C)>1 else C,N);return x,F,N
def hoop_(C_,R_,sides,cut,flat):      # a tube that closes on itself without a seam
    C_[-1]=C_[0];R_[-1]=R_[0];X,F,U,N=tube(C_,R_,sides,cut,flat=flat,cap=False,u0=v3(0,1,0));k=sides+1;X[-k:]=X[:k];N[-k:]=N[:k]=n_(N[:k]+N[-k:]);return X,F,U,N
def headr(a,y,far=.35):      # how far out his head reaches, looking along angle a at height y
    o=[]
    for q,h in zip(np.atleast_1d(a),np.broadcast_to(y,np.shape(np.atleast_1d(a)))):
        d=v3(np.sin(q),0,np.cos(q));t=BODYT.ray_cast(tuple(v3(HC[0],h,HC[2])+d*far),tuple(-d),far);o.append(far-t[3] if t[0] is not None else np.nan)
    o=np.array(o);b=np.isnan(o);o[b]=np.interp(np.where(b)[0],np.where(~b)[0],o[~b]) if (~b).any() else .05;return o
def headw(y):t=smooth(y,NK[1]+.045,NK[1]+.12)[:,None];u=smooth(y,NK[1]-.05,NK[1]+.01)[:,None];return W1('head')*t+(W1('neck_01')*u+W1('spine_03')*(1-u))*(1-t)
def turban(c):
    r=np.random.default_rng(50+c);A=np.linspace(-np.pi,np.pi,41);At=np.linspace(-np.pi,np.pi,37);yb=P.hd([0,P.eye[1]+.043,0])[1];rx,rz=.091*HK,.110*HK;top=P.hd([0,P.S[:,1][P.W[:,B.index('head')]>.5].max(),0])[1]+.034
    # the crown under the winding
    v=np.linspace(0,1,9);ph=v*np.pi/2;f=np.array([1+.030*np.sin(A*7+3*q+c)*np.sin(q*np.pi)+.02*np.sin(A*11-q*4) for q in v]);X=np.stack([HC[0]+np.sin(A)[None]*rx*np.cos(ph)[:,None]*f,(yb+.012+(top-yb-.012)*np.sin(ph))[:,None]*np.ones(41),HC[2]-.004+np.cos(A)[None]*rz*np.cos(ph)[:,None]*f],-1);fo=np.array([np.sin(A*9+q*7+c)*.5+.5 for q in v]);sheet('silk|mud',X,np.stack([np.tile(A*.35,(9,1)),np.tile(v[:,None]*.5,(1,41))],-1),W1('head'),CLOTH*(.66+.42*fo)[...,None]*np.ones(3),HC,True)
    n=6;A=np.linspace(-np.pi,np.pi,31)      # the winding: long flat bands pulled tight, each lapped over the one above it, with a hard lower edge
    pf=np.array([[.026,-.010],[.020,.0045],[.004,.0085],[.0015,.0055],[-.013,.0120],[-.0165,.0105],[-.0170,-.006]]);tn=np.array([.40,.74,1.06,.64,1.16,.74,.20])
    for i in range(n):
        q=1-i/(n-1);ti=r.uniform(.012,.021)*(1 if i%2 else -1);y0=yb+.010+.064*HK*q-.012*np.cos(A)*(q<.6)+ti*np.sin(A+.5*i)+r.uniform(-.006,.006)*np.cos(A*2+i);w_=1+.16*np.sin(A+i*2.3);X=[]
        for dy,dr in pf:
            y=y0+dy*w_*HK;k=np.sqrt(np.clip(1-(np.clip(y-yb-.012,0,None)/(top-yb+.004))**2,.05,1));rr=k/np.sqrt((np.sin(A)/rx)**2+(np.cos(A)/rz)**2)+dr*HK+.0030*i+.012*np.sin(np.pi*min(1,q*1.15));X.append(np.c_[HC[0]+np.sin(A)*rr,y,HC[2]-.004+np.cos(A)*rr])
        sheet('silk|headwrap',np.array(X),np.stack([np.tile(pf[:,:1]*9+i*.13,(1,31)),np.tile(A*.45,(len(pf),1))],-1),W1('head'),CLOTH*(tn[:,None]*(1+.05*r.normal())*(1+.07*np.sin(A*5+i*1.7)))[...,None]*np.ones(3),np.tile(HC,(len(pf)*31,1)),True)
    # the cloth that frames his face and goes down inside the scarf
    g=1.02;nu=33;a=np.linspace(g,TW-g,nu);nv=9;v=np.linspace(0,1,nv);X=[];cs=[]
    for q in v:
        y=yb+.020+(NK[1]-.010-yb-.020)*q;h=np.maximum(headr(a,y),.052*HK);lo=.118+.004*np.cos(a);bk=np.maximum(-np.cos(a),0);k=np.clip((q-.35+.40*bk)/(.65+.25*bk),0,1);k=k*k*(3-2*k);rr=(h+.013+.020*np.maximum(-np.cos(a),0))*(1-k)+np.maximum(lo,h+.012)*k+.013*crest(a*7+q*4+c)*(.3+q);fr=np.exp(-((np.minimum(a,TW-a)-g)/.20)**2);rr=rr+.012*fr;X.append(np.c_[HC[0]+np.sin(a)*rr,np.full(nu,y),HC[2]*(1-k)+NK[2]*k+.010*k+np.cos(a)*rr-.020*bk*k]);cs.append((.58+.52*crest(a*7+q*4+c))*(1-.12*q)+.12*fr)
    X=np.array(X);X=nd.gaussian_filter1d(X,1.,axis=1,mode='nearest');sheet('silk|mud',X,np.stack([np.tile(a*.35,(nv,1)),np.tile(v[:,None]*.9,(1,nu))],-1),headw(X[...,1].ravel()),CLOTH*np.array(cs)[...,None]*np.ones(3),HC*[1,0,1]+[0,NK[1],0])
    for e in (0,-1):SM.bead(X[:,e],.0050,'silk|mud',CLOTH*1.05,headw(X[:,e,1]),5,False,step=.02)
def scarf(c):
    r=np.random.default_rng(70+c);A=np.linspace(-np.pi,np.pi,31)
    for i,(y,ra,th) in enumerate(((-.030,.142,.034),(.004,.120,.031),(.034,.104,.026))):
        s=r.uniform(0,6.28);fr=np.cos(A)*.5+.5;yy=NK[1]+y+.012*np.sin(A+s)+.010*np.sin(2*A+s)-(.040+.006*i)*fr**2+.030*(1-fr)**2;rr=ra*(1+.05*np.sin(2*A+s))+.012*fr;C_=np.c_[np.sin(A)*rr*1.10,yy,NK[2]+.012+np.cos(A)*rr];R_=th*(1+.16*np.sin(A*3+s)+.08*np.sin(A*8+s));X,F,U,N=hoop_(C_,R_,9,lambda t,a,i=i:.34*crest(a*4+t*TU*2+i)-.12,flat=1.12);FG.put('silk|mud',X,F,U*[.8,4],headw(X[:,1]-.02),CLOTH*((.62+.52*crest(U[:,0]*TW*4+U[:,1]*TU*2+i)))[:,None]*1.04,N)
def upper(c):      # the robe over his chest: two sides, the left over the right
    nz=Noise(6+c);Q=V.copy();E_=eased(V,F_,34,.6);N_=normals(E_,F_);ch=smooth(V[:,1],TOPK-.16,TOPK-.08)*(1-smooth(arm,.45,.8));push=np.maximum(((V-E_)*N_).sum(1),0);A_,d_=rings(V,F_)
    for _ in range(10):push=np.maximum(push,.5*push+.5*(A_@push)/np.maximum(d_,1))
    Q=V+(E_+N_*(push*.9)[:,None]-V)*ch[:,None];K0=Surface(Q,F_,P.W).part((V[:,1]>TOPK-.17)&(V[:,1]<NK[1]+.05)&(arm<.75)).finer(1,.4);x,y,z=K0.V.T;sh=J['arm_L_01'][0];cut_=np.minimum.reduce([sh+(.004 if TROU else .012+.03*nz(K0.V,14.))-np.abs(x),NK[1]+.022-y+.15*np.abs(x),y-TOPK+.060]);yv=TOPK+.17
    for sg,o in ((-1,.012),(1,.026)):
        line=x*sg+.020+(yv-y)*.42;front=smooth(z,-.03,.01);f=np.minimum(cut_,np.where(front>.02,line*.9+(1-front)*.3,.3) if sg>0 else np.where(front>.02,line*.9+(1-front)*.3,-.05))
        if not TROU and sg<0:f=np.minimum(cut_,np.where(front>.02,line*.9+(1-front)*.3,-.05)-.0)
        K=K0.cut(f);p=K.V;bk_=smooth(-p[:,2],-.02,.05);g=np.sin((p@n_(v3(sg*.80,-.50,.1)))*11*6.283+2.4*nz(p,4.))*.5+.5;g=g*(1-bk_)+bk_*(.55+(.12+.34*(1-smooth(p[:,1],TOPK+.06,TOPK+.34)))*np.sin(p[:,0]*(1-.25*(p[:,1]-TOPK)/.4)*88+1.3*nz(p*[1,.3,1],6.)));el=(p[:,0]*sg+.020+(yv-p[:,1])*.42)*.9
        if TROU:hy=np.clip((p[:,1]-TOPK)/.36,0,1);wd=.055+.125*hy**.8;s_=p[:,0]*sg/wd+.30*(1-hy)*nz(p*[1,.4,1],5.)*.35;g=crest(s_*(8.5 if sg>0 else 8.)+.8,1.25)*(.45+.75*np.exp(-((hy-.45)/.42)**2))*(1-.0*bk_)      # folds let down from the shoulder and drawn in at the belt
        col=smooth(-el,-.036,-.028)*smooth(p[:,2],.0,.03);SM.shell(K,'silk|mud',ROBE*((.62+(.46 if not TROU else .58)*g)*(1-col)+1.12*col)[:,None]*(1 if sg>0 else .92),(o+.010*g*(1-col)+.011*col+.0015*nz(p,14.)) if not TROU else (.006 if sg<0 else .015)+.021*g*(1-col)*(1-.8*smooth(np.abs(p[:,0]),sh-.05,sh))+.008*col,.012,4.5,rim=.0075 if not TROU else .0045,rimtone=ROBE*.80)
def sleeve(S,m,c):
    a,b,e=[J[f'arm_{S}_0{i}'] for i in (1,2,3)];r=np.random.default_rng(90+c*2+(m>0));ph=r.uniform(0,6.28,5);end=.90 if TROU else .62;nU=40 if TROU else 34;nT=17 if TROU else 11;A=np.linspace(0,TW,nU+1);t=np.linspace(0,1,nT);st=a+(a-b)*(.40 if TROU else .24)+v3(-m*.012,.006,0);C_=curve([st,a*.5+b*.5,b,b+(e-b)*end],nT) if TROU else np.array([st+(a+(b-a)*end-st)*u for u in t]);T=n_(np.gradient(C_,axis=0));X=[];W=[];co=[]
    for i,u in enumerate(t):
        up=n_(v3(0,1,0)-T[i]*T[i][1]);sd=np.cross(T[i],up);h=[BODYT.ray_cast(tuple(C_[i]+o*.25),tuple(-o),.25)[3] for o in (up,-up,sd,-sd)];rr=np.clip(max([.25-q for q in h if q is not None and q<.25]+[.035]),.03,.060 if TROU else .095);rr=(rr+(.007 if TROU else .009))*(1-(.62 if TROU else .42)*(1-smooth(np.array([u]),0,.20 if TROU else .16)[0]))+(.020*u if TROU else .010*u);lo=np.maximum(-np.cos(A),0);D=(.085*smooth(u,.35,1.)**1.5) if TROU else 0;fo=np.sin(A*5+ph[0]+u*6)*.5+np.sin(A*8+ph[1]-u*9)*.35;ring=np.sin(u*(34 if TROU else 12)+1.6*np.sin(A+ph[2])+ph[3])*smooth(np.array([u]),.08,.22)
        if TROU:fo=(crest(A*5+ph[0]+u*2.2,1.2)*1.9-.45)*(.35+.9*smooth(np.array([u]),.05,.7)[0]);ring=(crest(u*21+2.4*np.sin(A+ph[2])+ph[3],1.4)*2-1)*np.exp(-((u-.52)/.13)**2)
        off=(0 if TROU else 1)*np.maximum(0,u-.55)/.45*(.035*np.sin(A*3+ph[4])+.05*np.maximum(0,np.sin(A*7+ph[1]))**2)
        X.append(C_[i]+up*(np.cos(A)*(rr+.005*ring))[:,None]+sd*(np.sin(A)*(rr+.008*fo+.006*ring))[:,None]-v3(0,1,0)*(lo**1.3*D)[:,None]-T[i]*off[:,None]);co.append(.66+.22*(ring*.5+.5)+.20*(fo*.6+.5) if not TROU else .60+.34*np.clip(fo*.5+.25,0,1)+.12*ring);k=smooth(np.array([u]),.40,.66)[0] if TROU else 0;w=pick(f'arm_{S}_01',nU+1)*(1-k)+pick(f'arm_{S}_02',nU+1)*k;q=smooth(np.array([u]),0,.14)[0];W.append(w*(.20+.80*q)+pick('spine_03',nU+1)*(.80-.80*q))
    X=np.array(X)
    if TROU:k=nT-6;Cq=C_[k:,None];Li=Cq+(X[k:]-Cq)*(1-.013/np.linalg.norm(X[k:]-Cq,axis=-1,keepdims=True));Li=Li[:,::2];sheet('silk|mud',Li,np.stack([np.tile(A[::2]*.5,(6,1)),np.tile(t[k:,None]*2.4,(1,nU//2+1))],-1),np.array(W)[k:,::2],ROBE*np.linspace(.12,.42,6)[:,None,None]*np.ones((6,nU//2+1,3)),Li.reshape(-1,3)*2-np.repeat(C_[k:],nU//2+1,0)*1.0,True)      # the dark inside of the cuff
    sheet('silk|mud',X,np.stack([np.tile(A*.5,(nT,1)),np.tile(t[:,None]*2.4,(1,nU+1))],-1),np.array(W),ROBE*np.clip(np.array(co),0,1.1)[...,None]*np.ones(3),np.repeat(C_,nU+1,0),True);SM.bead(X[-1],.0085 if not TROU else .0045,'silk|mud',ROBE*.72,W[-1],6,True,step=.018)
def coat_(c):      # the robe below the sash: open in front, swept out to both sides, torn at the hem
    r=np.random.default_rng(110+c);g_=.50;nu,nv=92,17;a=np.linspace(g_,TW-g_,nu);v=np.linspace(0,1,nv);rb=nd.gaussian_filter1d(R.girth(TOPK-.02,a),2)+.036;rh=nd.gaussian_filter1d(R.girth(TOPK-.13,a),3)+.062;ph=np.cumsum(r.uniform(.6,1.45,nu));ph=ph/ph[-1]*TW*10;am=nd.gaussian_filter1d(r.uniform(.4,1.6,nu),4);side=np.abs(np.sin(a));bk=np.maximum(-np.cos(a),0);tear=np.zeros(nu);i=0
    while i<nu:w=int(r.integers(5,13));k=np.arange(w);tip=r.uniform(.25,.75)*w;tear[i:i+w]=(r.uniform(0,.6)+r.uniform(.5,1.2)*np.abs((k-tip)/w)*1.3)[:max(0,min(w,nu-i))];i+=w
    ln=(TOPK-HEM)*(1+.06*side-(.24 if STAR==2 else .30)*np.clip(tear,0,1.6));fl={2:.15,3:.27}[STAR];X=[];co=[]
    for q in v:
        k=smooth(np.array([q]),0,.22)[0];s=crest(ph+1.1*q,1.1);rr=rb*(1-k)+rh*k+fl*q**1.35*(.35+.9*side+.35*bk)+.050*am*s*smooth(np.array([q]),.03,.6)[0]*(.4+.9*q);y=TOPK-ln*q*(1-.05*q*side);X.append(np.c_[np.sin(a)*rr,y,np.cos(a)*rr*.92-.005-.05*q**1.5*(1-bk*.2)]);co.append((.56+.52*s)*(1-.30*smooth(np.array([q]),.6,1.05)[0]))
    X=np.array(X);y=X[...,1].ravel();x=X[...,0].ravel();q=np.repeat(v,nu);hip=1-smooth(q,.10,.42);lft=smooth(x,-.16,.16);W=pick('hips',len(x))*hip[:,None]
    for S,w in (('L',lft),('R',1-lft)):
        if LINKS==1:W+=pick(f'tail_{S}_1',len(x))*((1-hip)*w)[:,None]
        else:d=smooth(q,.42,.70);W+=(pick(f'tail_{S}_1',len(x))*(1-d)[:,None]+pick(f'tail_{S}_2',len(x))*d[:,None])*((1-hip)*w)[:,None]
    C_=ROBE*np.array(co)[...,None]*np.ones(3)*(1-np.array([.0,.06,.12])*v[:,None,None]);sheet('silk|mud',X,np.stack([np.tile(a*1.0,(nv,1)),np.tile(v[:,None]*2.6,(1,nu))],-1),W,C_,v3(0,.7,0)+np.zeros((nv*nu,3)) if False else np.c_[np.zeros(nv*nu),y,np.zeros(nv*nu)]);W=W.reshape(nv,nu,-1);SM.bead(X[-1],.0050,'silk|mud',ROBE*.52,W[-1],5,False,step=.018)
    for e in (0,-1):SM.bead(X[:,e],.0055,'silk|mud',ROBE*1.05,W[:,e],6,False,step=.02)
def trousers(c):
    r=np.random.default_rng(130+c)
    for S,m in (('L',1),('R',-1)):
        h,k,a=[J[f'leg_{S}_0{i}'] for i in (1,2,3)];ph=r.uniform(0,6.28,5);C_=curve([h+v3(-m*.010,.03,0),h*.5+k*.5,k+v3(0,0,.004),k*.5+a*.5,a+v3(0,.035,.0)],23);t=np.linspace(0,1,23);A=np.linspace(0,TW,25);T=n_(np.gradient(C_,axis=0));rad=np.interp(t,[0,.12,.30,.48,.62,.80,.93,1.],[.088,.098,.108,.110,.116,.112,.076,.056]);X=[];co=[];W=[]
        for i,u in enumerate(t):
            f=n_(v3(0,0,1)-T[i]*T[i][2]);s=np.cross(f,T[i]);fo=np.sin(A*8+ph[0]+1.2*np.sin(u*7))*.6+np.sin(A*5+ph[1]-u*4)*.4;sag=np.sin(u*46+1.4*np.sin(A*2+ph[2]))*smooth(np.array([u]),.52,.80)[0];rr=rad[i]+(.0095*fo*(1-.3*(u>.95))+.0075*sag);X.append(C_[i]+f*(np.cos(A)*rr)[:,None]+s*(np.sin(A)*rr)[:,None]);co.append(.70+.20*(fo*.5+.5)+.16*(sag*.5+.5));w=smooth(np.array([u]),.40,.58)[0];q=smooth(np.array([u]),.93,1.)[0];p=1-smooth(np.array([u]),.0,.10)[0];W.append((pick(f'leg_{S}_01',25)*(1-w)+pick(f'leg_{S}_02',25)*w)*(1-.5*p)*(1-q*.6)+pick('hips',25)*.5*p*(1-q*.6)+pick(f'leg_{S}_03',25)*q*.6)
        X=np.array(X);sheet('silk|band',X,np.stack([np.tile(A/TW*1.,(23,1)),np.tile(t[:,None]*1.12+.13*c,(1,25))],-1),np.array(W),np.array(co)[...,None]*np.ones(3)*[1,.97,.94],np.repeat(C_,25,0),True);SM.bead(X[-1],.011,'silk|mud',SASH*.8,W[-1],6,True,step=.02)
    q,f=boss(1.,120,1.);FG.put('silk|band',q*[.150,.13,.115]+(J['leg_L_01']+J['leg_R_01'])/2+v3(0,.0,-.005),f,q[:,:2]*.2,'hips',np.ones(3)*.5)
def shoes():
    for S,m in (('L',1),('R',-1)):
        K=BB.part((V[:,1]<.15)&(V[:,0]*m>0)&(arm<.1));K=Surface(K.V,K.F,K.W).eased(70,.6);v=K.V;n=K.N;z1=v[:,2].max();z0=v[:,2].min();t=smooth(v[:,2],z1-.10,z1);cx=v[v[:,2]>z1-.03][:,0].mean();v=v+n*(.013+.004*(1-t))[:,None];v[:,0]=v[:,0]*(1-.62*t**1.6)+cx*.62*t**1.6;v[:,2]+=.050*t**2.5;v[:,1]=np.maximum(v[:,1]+.040*t**4,.004);K.V=v;K.N=normals(v,K.F);Q=K.cut(.118-v[:,1]+.010*np.cos((v[:,2]-z0)*20));SM.shell(Q,'silk|grain',SHOE*(.82+.30*smooth(Q.V[:,1],.0,.07))[:,None],.0,.008,7.,rim=.008,rimtone=SHOE*.7)
        o=Q.V[Q.V[:,1]<.020]
        if len(o)>6:
            from scipy.spatial import ConvexHull
            h=o[ConvexHull(o[:,[0,2]]).vertices];SM.bead(np.c_[h[:,0],np.full(len(h),.010),h[:,2]],.0095,'silk|grain',SHOE*.55,W1(f'leg_{S}_03')*1.,6,True,step=.02) if False else SM.bead(np.c_[h[:,0],np.full(len(h),.010),h[:,2]],.0095,'silk|grain',SHOE*.55,pick(f'leg_{S}_03',len(h)),6,True,step=.02)
HM='silk|hair'
if TROU:HM='silk|headhair';FG.tex['headhair']=FG.tex['hair']      # a beard on a crowded board keeps every lock (build.mjs spares a head)
def beard(c,Vk):      # short, close and dark: thick little locks along the jaw
    T=bvh(Vk,F_);r=np.random.default_rng(150+c);n=30 if not TROU else (15,17,14,15,17)[c]
    def snap(p):q=T.find_nearest(tuple(p));return np.array(q[0]),np.array(q[1])
    for lay in range(2 if TROU else 0):
        for i in range(n):
            a=((i+.5)/n*2-1)*.90+r.normal()*.02;ax=abs(a);sg=np.sign(a);p,no=snap(P.hd([sg*np.interp(ax,[0,.35,.7,1],[0,.036,.058,.067]),np.interp(ax,[0,.35,.7,1],[.722,.727,.744,.790])+.011*lay+.003*r.normal(),np.interp(ax,[0,.35,.7,1],[.152,.132,.090,.058])]));L_=(.030+.016*(1-ax))*r.uniform(.85,1.3)*(1.4 if c in (1,4) else 1.12);d=n_(no*.55+v3(-sg*.10,-1,.10));C_=bez([p-no*.004,p+no*.007+d*L_*.3,p+d*L_*.7+no*.006,p+d*L_],5);R.lock(C_,.0088*(2.15 if TROU else 1.)*np.array([.8,1.,.95,.70,.10]),HAIR*r.uniform(.8,1.25),pick('jaw' if ax<.6 else 'head',5),4,.7,.6,seed=i,mat=HM)
    for sg in (-1,1):
        for i in range(3 if TROU else 0):p,no=snap(P.hd([sg*(.005+.010*i),.7655-.0015*i,.165]));e,_=snap(P.hd([sg*(.022+.010*i),.750-.004*i,.150]));C_=bez([p-no*.002,p+no*.007,e+no*.006,e+v3(0,-.006,0)],5);R.lock(C_,.0066*np.array([.6,1.,1.,.7,.1]),HAIR,pick('head',5),4,.7,.5,seed=i,mat=HM)
        for i in range(3):p,no=snap(P.hd([sg*(.013+.013*i),P.eye[1]+.026+.0025*(i==1),.155]));e=p+v3(sg*.018,.002-.003*i,-.003);C_=bez([p-no*.002,p+no*.0025+v3(sg*.006,.001,0),e+no*.0005],4);R.lock(C_,.0038*np.array([.7,1.,.8,.1]),HAIR,pick('head',4),4,.7,.5,seed=i,mat=HM)
# ------------------------------------------------------------------ what they carry, made where it stands in the idle and carried back to the hand at rest
Gs,Xs=M0.solve(M0.stand)
def held(S,bone=None):
    b=bone or f'arm_{S}_03';G_b,X_b=Gs[b],Xs[b];return b,(lambda p:(np.asarray(p,float)-X_b)@G_b+J[b]),X_b+G_b@(M0.hand[S]['at']-J[f'arm_{S}_03'])
class To:      # writes into FG through a change of place
    def __init__(s,f):s.f=f;s.B=B
    def put(s,mat,X,F,UV=None,W=None,C=None,N=None):x=s.f(X);n=None if N is None else s.f(np.asarray(N))-s.f(np.zeros((1,3)));FG.put(mat,x,F,UV,W,C,n)
    def bone(s,n,k):return FG.bone(n,k)
def spear(S='R',total=2.36,seed=0):
    b,f,p=held(S);K=Smith(To(f),B,1.3);x,z=p[0],p[2];r=np.random.default_rng(seed);y=np.linspace(.012,total-.40,22);C_=np.c_[x+.004*np.sin(y*5+seed),y,z+.004*np.cos(y*4+seed)];K.tube(C_,np.full(22,.0165)*(1+.07*np.sin(y*19+seed)),'silk|grain',b,WOOD*(.85+.2*(np.sin(y[:1]*9)*.5+.5)),9,uv=(1,7));t=total-.42;BR=BRONZE*1.02
    K.lathe([(-.05,.018),(-.045,.026),(-.03,.026),(-.02,.021),(.05,.023),(.06,.030),(.075,.030),(.085,.022),(.13,.016)],v3(x,t,z),(0,1,0),'metal|blade',b,G_(150,92,50),12,(1,3))
    K.lathe([(-.02,.0),(.0,.019),(.02,.024),(.07,.021),(.075,.017)],v3(x,.02,z),(0,1,0),'metal|beaten',b,BR*.8,10,(1,2))
    for y_ in (.62,.66,1.58,1.62):K.lathe([(-.012,.017),(-.008,.0225),(.008,.0225),(.012,.017)],v3(x,y_*total/2.36,z),(0,1,0),'silk|mud',b,SASH*.7,9,(1,1))
    h=.36;ys=np.linspace(0,1,13);w=np.interp(ys,[0,.10,.24,.34,.60,.85,1],[.016,.027,.047,.049,.034,.015,.0012]);P_=[]      # a leaf of bronze with a ridge down each face
    for q,w_ in zip(ys,w):th=.0135*(1-.75*q);P_.append([[x-w_,t+.10+h*q,z],[x-w_*.45,t+.10+h*q,z+th*.45],[x,t+.10+h*q,z+th],[x+w_*.45,t+.10+h*q,z+th*.45],[x+w_,t+.10+h*q,z],[x+w_*.45,t+.10+h*q,z-th*.45],[x,t+.10+h*q,z-th],[x-w_*.45,t+.10+h*q,z-th*.45],[x-w_,t+.10+h*q,z]])
    X=np.array(P_);u=np.tile(np.linspace(-1,1,9)[None],(13,1));sheet('metal|blade',X,np.stack([X[...,0]*2.2,X[...,1]*2.2],-1),FG.bone(b,117),G_(206,132,66)*np.tile([1.75,.72,.62,.80,1.55,.80,.62,.72,1.75],(13,1))[...,None],np.repeat(X.mean(1),9,0),False,To(f))
def round_(S='L',rad=.335,broken=False,n=v3(.0,.02,1.)):
    b,f,p=held(S);G=To(f);K=Smith(G,B,1.25);n=n_(n);ux=n_(np.cross([0,1,0],n));uy=np.cross(n,ux);o=p+n*.075;pt=lambda r,a,d:o+(ux*np.cos(a)[...,None]+uy*np.sin(a)[...,None])*r[...,None]+n*np.asarray(d)[...,None];nA=61;A=np.linspace(0,TW,nA);dish=lambda q:.062*(1-q**2)-.012*np.exp(-((q-.93)/.035)**2)*0;rg=np.random.default_rng(6)
    rm=np.ones(nA)
    if broken:
        for a0,w,d in ((.55,.42,.52),(1.15,.22,.30),(5.55,.30,.34),(3.7,.16,.20)):da=(A-a0+np.pi)%TW-np.pi;rm=np.minimum(rm,1-d*np.clip(1-np.abs(da)/w,0,1)**.6)
        rm=np.clip(rm*(1-.05*np.abs(rg.normal(size=nA))*(rm<.985)),.3,1);rm[-1]=rm[0]
    q=np.array([0,.12,.24,.36,.48,.60,.72,.82,.90,.955,1.]);r=q[:,None]*rm[None]*rad;aa=np.tile(A,(len(q),1));dd=dish(r/rad)+.010*np.exp(-((r/rad-.60)/.030)**2)+(.0025*np.sin(aa*17+r*70) if broken else 0);X=pt(r,aa,dd);U=np.stack([r*np.cos(aa),r*np.sin(aa)],-1)*1.45;tone=(WOOD*1.95 if broken else BRONZE);c=(.80+.26*smooth(r/rad,.1,1.)+(.16*(np.floor((r*np.cos(aa))/.062)%2) if broken else 0))[...,None]*np.ones(3)*(1-.35*np.exp(-((r/rad-.55)/.03)**2))[...,None];mat='silk|grain' if broken else 'metal|beaten';ctr=np.tile(o-n*.6,(X.shape[0]*nA,1));sheet(mat,X,U,FG.bone(b,X.shape[0]*nA),tone*c,ctr,True,G)
    Y=pt(r,aa,dd-.016);sheet('silk|grain',Y,U,FG.bone(b,Y.shape[0]*nA),WOOD*.7,np.tile(o+n*.8,(Y.shape[0]*nA,1)),True,G);sheet(mat,np.array([X[-1],Y[-1]]),np.stack([U[-1],U[-1]+.02]),FG.bone(b,2*nA),tone*.6,np.tile(o,(2*nA,1)),True,G)
    if broken:
        ok=rm>.985;i=0
        while i<nA:      # the bronze rim, where it has not been hacked away
            if ok[i]:
                j=i
                while j+1<nA and ok[j+1]:j+=1
                if j-i>4:K.bead(X[-1][i:j+1]-n*.004,.0135,'metal|beaten',BRONZE,pick(b,j-i+1),8,False,step=.03)
                i=j
            i+=1
        for a0,l,w in ((2.2,.27,.016),(4.6,.24,.014),(.1,.2,.013)):s=np.linspace(.10,.10+l,8);K.bead(pt(s,np.full(8,a0)+.12*np.sin(s*20),dish(s/rad)+.004),.0045,'silk|grain',WOOD*.32,pick(b,8),4,False,step=.02)
    else:
        K.bead(X[-1]-n*.004,.0155,'metal|beaten',BRONZE*1.04,pick(b,nA),9,True,step=.028)
        for a0 in np.arange(16)/16*TW:q_,f_=boss(.0105,14,.7);K.FG.put('metal|beaten',pt(np.array([rad*.90]),np.array([a0]),np.array([dish(.90)+.004]))[0]+q_[:,0:1]*ux+q_[:,1:2]*uy+q_[:,2:]*n,f_,q_[:,:2]*4,b,BRONZE*1.15)
    d0=dish(0.)-.006;K.lathe([(d0,.112),(d0+.012,.112),(d0+.016,.100),(d0+.012,.092),(d0+.014,.080),(d0+.034,.070),(d0+.058,.050),(d0+.072,.026),(d0+.078,.012),(d0+.092,.0)],o,n,'metal|beaten',b,BRONZE*1.12,26,(2,3),front=uy)
CLOTH=ROBE*1.06;PALE=G_(204,170,120)
def clothes(c):
    global CLOTH;CLOTH=PALE*[1.,.90,1.06][c%3]
    upper(c);[sleeve(S,m,c) for S,m in (('L',1),('R',-1))];turban(c);scarf(c);coat_(c);trousers(c);shoes()
    for i,(dy,r_,l_) in enumerate(((-.030,.026,.034),(.010,.031,.040),(.046,.023,.034))):R.roll(TOPK-.01+dy,r_,SASH*(1.05-.08*i),i+c*5,l_)
if STAR==1:
    upper(0);[sleeve(S,m,0) for S,m in (('L',1),('R',-1))];R.skirt(ROBE,rag=.36,seed=14,folds=14,slim=.50,flare=.0,nU=126,nV=18,over=.45)
    for i,(dy,r_,l_) in enumerate(((-.030,.020,.012),(.002,.025,.018),(.032,.020,.012))):R.roll(TOPK-.01+dy,r_,SASH*(1.05-.10*i),i,l_)
    t=np.linspace(0,1,20);pts=[]      # the strap of the bag he no longer has
    for q in t:y=NK[1]-.015-(NK[1]-.02-TOPK-.02)*q;x_=-.115+.27*q;h=R.torso.ray_cast((x_,y,.6),(0,0,-1),.9);pts.append([x_,y,(h[0][2] if h[0] is not None else .08)+.054])
    pts=nd.gaussian_filter1d(np.array(pts),1.,axis=0,mode='nearest');w=smooth(pts[:,1],TOPK,TOPK+.2)[:,None];SM.tube(pts,np.full(20,.017),'silk|mud',pick('spine_03',20)[0]*.6+pick('spine_01',20)[0]*.4,SASH*.62,8,flat=.45,uv=(1,5),u0=n_(np.cross(pts[-1]-pts[0],[0,0,1])))
    beard(0,V);r=np.random.default_rng(5);sc=V[(P.W[:,B.index('head')]>.5)];pts=[]      # cropped hair, close to the skull
    for i in range(900):
        z=r.uniform(-.62,1);a=r.uniform(0,TW);d=n_(v3(np.sqrt(max(0,1-z*z))*np.sin(a),z,np.sqrt(max(0,1-z*z))*np.cos(a)));h=BODYT.ray_cast(tuple(HC+d*.3),tuple(-d),.3)
        if h[0] is None:continue
        p=np.array(h[0]);q=(p-J['head'])/HK+J['head']+[0,P.g,0]
        if q[1]<np.interp(q[2],[-.05,.02,.07,.10,.13],[.705,.765,.845,.875,P.eye[1]+.066]) or (abs(q[0])>.066 and .775<q[1]<.85 and q[2]>.0):continue
        if all(np.linalg.norm(p-k)>.0118 for k in pts):pts.append(p);no=np.array(h[1]);e=n_(no*.5+v3(.2*r.normal(),-.5,-.6*(z>.3)));C_=bez([p-no*.004,p+no*.008,p+no*.009+e*.009,p+no*.005+e*.016],4);R.lock(C_,.0084*np.array([.8,1.1,1.05,.5]),HAIR*r.uniform(.8,1.5),pick('head',4),4,.75,.4,seed=i)
    spear();round_(broken=True,n=v3(.62,.05,.78),rad=.31)
    UPS=P.UP
