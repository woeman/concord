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
    SM.scales(pts+nr*off,nr,dn,ww,size,'metal|metal',tone,.09,lift,.16,seed,cols=5,rows=3);return len(pts)
B1=body.finer(1);st=B1.m['still'];ARMf=B1.W[:,[P.B.index(b) for b in P.B if b.startswith(('arm','fist','index','thumb')) and 'collar' not in b]].sum(1);Vb=B1.V
nb=len(V);B0=Surface(B1.V[:nb],body.F,P.W,still=st[:nb]);plain=lambda f:B0.cut(np.asarray(f)[:nb])      # plates that lie smooth need only the body's own corners
sj,ej={q:J[f'arm_{q}_01'] for q in 'LR'},{q:J[f'arm_{q}_02'] for q in 'LR'};wj={q:J[f'arm_{q}_03'] for q in 'LR'}
along=lambda X,q:(X-sj[q])@n_(ej[q]-sj[q]);side=np.where(Vb[:,0]>0,'L','R');HEADW=B1.W[:,bi('head','jaw')].sum(1);al_=np.where(Vb[:,0]>0,along(Vb,'L'),along(Vb,'R'));UPL=np.linalg.norm(ej['L']-sj['L'])
SLEEVE={2:.125,3:.215}[STAR];neckr=np.hypot(Vb[:,0]/.105,(Vb[:,2]-.018)/.098);neckline=np.where(Vb[:,1]>1.40,(neckr-1)*.09,.2)
low=ARM_=np.where(ARMf>.02,(SLEEVE-al_),.3);shirt=np.minimum(np.minimum(neckline,low),np.minimum(Vb[:,1]-1.075,(.30-HEADW)*.1));fl=np.abs(st[:,0])<.9
Q=B1.cut(shirt);Q.eased(4,.5);q0=shirt[:len(V)];Q_=body.cut(q0);SM.shell(Q_,'silk|leather',LEATHER*.62,.007,.005,6.)
# torso rows, then the sleeves
ar=lambda S_:S_.W[:,[P.B.index(b) for b in P.B if b.startswith(('arm','fist','index','thumb')) and 'collar' not in b]].sum(1)
Q.V=Q.V.copy();qa=ar(Q);tq=np.where(Q.V[:,0]>0,along(Q.V,'L'),along(Q.V,'R'));SW,SHT,ST=(.0325,.046,.0300) if not GOLD else (.0305,.043,.0280)
body_part=Q.part((tq<.035)|(qa<.30));nsc=rows(body_part,body_part.V[:,1],np.arange(1.088,1.53,ST)[::-1],SW*.93,lambda X:np.arctan2(X[:,0],X[:,2]+.02),.010,(SW,SHT),PLATE,1,keep=lambda X:~((np.hypot(X[:,0]/.110,(X[:,2]-.018)/.102)<1.02)&(X[:,1]>1.41))&~(GOLD&(X[:,2]>.03)&(X[:,1]>1.235+.18*np.abs(X[:,0]))&(X[:,1]<1.40)&(np.abs(X[:,0])<.135)))
for q in 'LR':
    sg=1 if q=='L' else -1;S_=Q.part((Q.V[:,0]*sg>.10)&(tq>-.03));ax=n_(ej[q]-sj[q]);u=n_(np.cross(ax,[0,0,1.]));v=np.cross(ax,u);nsc+=rows(S_,-along(S_.V,q),-np.arange(.005,SLEEVE-.012,ST),SW*.93,lambda X:np.arctan2((X-sj[q])@u,(X-sj[q])@v),.011,(SW,SHT),PLATE,3+sg)
print('scales',nsc,flush=True)
# a collar plate at the neck, and a bronze edge to each sleeve
col=np.minimum(np.minimum((neckr-.90)*.09,(1.62-neckr)*.09),np.where(ARMf<.25,.1,-.1));C_=plain(np.where((Vb[:,1]>1.36)&(HEADW<.35)&(np.abs(st[:,0])<.2),col,-.1));C_.eased(4,.6);C_.loops=[l for l in C_.loops if tidy(C_.V[l])[-1]>.2];SM.shell(C_,'metal|metal',PLATE*1.02,.020,.006,5.,rim=.0050,rimtone=DARK if not GOLD else PLATE)
# ------------------------------------------------------------------ forearm guards, and shin guards at three stars
def guardplate(bone0,bone1,a,b,off,open_=None,ribs=3,tone=PLATE):
    p0,p1=J[bone0],J[bone1];ax=n_(p1-p0);l=np.linalg.norm(p1-p0);near=(Vb-p0)-((Vb-p0)@ax)[:,None]*ax;t=((Vb-p0)@ax)/l;f=np.minimum(t-a,b-t)*l;f=np.where(np.linalg.norm(near,axis=1)<.12,f,-.1)
    if open_ is not None:f=np.minimum(f,open_-n_(near)@np.array([0,0,-1.])*.05)
    G=plain(f);G.eased(3,.6);SM.shell(G,'metal|metal',tone,off,.005,6.,rim=.0042,rimtone=tone)
    for k in range(ribs):
        tt=a+(b-a)*(k+1)/(ribs+1);R_=plain(np.where(np.linalg.norm(near,axis=1)<.12,tt*l-t*l,-.1));R_.loops=[q for q in R_.loops if .12<tidy(R_.V[q])[-1]<.6]
        for q in R_.loops:SM.bead(R_.V[q]+R_.N[q]*(off+.001),.0036,'metal|metal',DARK if not GOLD else tone,R_.W[q],7)
for q in 'LR':
    guardplate(f'arm_{q}_02',f'arm_{q}_03',.24,.90,.0075)
    if GOLD:guardplate(f'leg_{q}_02',f'leg_{q}_03',.06,.90,.009,ribs=2)
# ------------------------------------------------------------------ three stars: a great gilded breastplate over the scales, and shoulder plates like roof tiles
if GOLD:
    x,y=np.abs(st[:,0]),Vb[:,1];fb=np.minimum(np.minimum(1.415-.25*np.maximum(x-.05,0)-y,y-(1.205+.55*np.maximum(.10-x,0)*0+.18*x)),.158-x);fb=np.where((Vb[:,2]>.0)&(ARMf<.2),fb,-.1);K=plain(fb);K.loops=[l for l in K.loops if tidy(K.V[l])[-1]>.2];K.eased(5,.6);SM.shell(K,'metal|metal',PLATE*1.03,.021,.007,5.,rim=.0058,rimtone=PLATE)
    v_,f_=boss(.030,200,.7);fr=B1.tree().ray_cast((0,1.335,.5),(0,0,-1),1.);c_=np.array(fr[0])+[0,0,.020];w_=FG.bone('spine_03',1)[0]
    SM.lathe([(0,.052),(.007,.052),(.011,.047),(.008,.041),(.010,.030),(.020,.023),(.026,.012),(.028,0)],c_,[0,0,1],'metal|metal','spine_03',PLATE,36)
    for k in range(16):a=k/16*6.2832;SM.lathe([(0,.0045),(.010,.0030),(.014,0)],c_+[np.cos(a)*.036,np.sin(a)*.036,.008],[0,0,1],'metal|metal','spine_03',PLATE,8)
for q in 'LR' if GOLD else 'R':   # shoulder plates (at two stars the cloak covers the left one)
    sg=1 if q=='L' else -1;ax=n_(ej[q]-sj[q]);up=n_(np.array([0,1.,0])-ax*ax[1]);
    for k in range(3 if GOLD else 2):
        t=al_;rad=(Vb-sj[q])-t[:,None]*ax;f=np.minimum(np.minimum(t-(-.050+.040*k),(.012+.043*k)-t),(n_(rad)@up+.10-.05*k)*.06);f=np.where((Vb[:,0]*sg>.09)&(np.linalg.norm(Vb-sj[q],axis=1)<.19),f,-.1);K=plain(f);K.loops=[l for l in K.loops if tidy(K.V[l])[-1]>.15];K.eased(5,.6);wd=K.W.copy();SM.shell(K,'metal|metal',PLATE*(1.02-.03*k),(.040-.006*k) if GOLD else (.030-.006*k),.007,5.,rim=.0050,rimtone=PLATE if GOLD else DARK)
# ------------------------------------------------------------------ the skirt of plates at three stars, over red cloth
if GOLD:
    nv,nu=KX.shape[:2];pts=[];nr=[];dn=[]
    for r_ in range(8):
        i=int((1+r_*2.55)/29*(nv-1));X=KX[i];k=tidy(X);n=int(k[-1]/.0315);u_=np.interp((np.arange(n)+.5*(r_%2))/n*k[-1],k,np.arange(nu));a=np.clip(u_.astype(int),0,nu-1);pts.append(X[a]);nr.append(n_(KN[i][a]*[1,0,1]));dn.append(n_(KX[min(i+3,nv-1)][a]-X[a]))
    pts,nr,dn=pts[::1],nr,dn;pts,nr,dn=map(np.vstack,(pts,nr,dn));SM.scales(pts+nr*.009,nr,dn,kweights(pts),(.0325,.052),'metal|metal',PLATE,.08,.003,.12,9,cols=5,rows=3)
# ------------------------------------------------------------------ the crest: red horsehair from a ridge on the helmet, falling behind him
def crest(n,hgt,tail,tone,start,stop,rad=.0062,flow=1.):
    r=np.random.default_rng(8);mid=HM[:,36];bak=HM[:,0];ridge=np.vstack([mid[::1],bak[::-1][1:]]);k=tidy(ridge);F_=lambda t:np.array([np.interp(t*k[-1],k,ridge[:,i]) for i in range(3)]);ts=np.linspace(start,stop,n);cen=P.hd([0,.90,.03])
    SM.bead(np.array([F_(t)+n_(F_(t)-cen)*.004 for t in np.linspace(start-.02,stop+.02,40)]),.0085,'metal|metal',METAL,pick('head',40),9,False)
    core=[]
    for i,t in enumerate(np.repeat(ts,3)):
        o=F_(t);out=n_(o-cen);x=(i%3-1)*.009+r.normal()*.002;p_=o+[x,0,0];q=(t-start)/(stop-start);ln=(hgt*(.75+.45*np.sin(np.pi*min(1,q*1.1)))+tail*q**1.5)*r.uniform(.92,1.06);v=n_(out+[x*9,0,-.15]);path=[p_-out*.004];m=8
        for j in range(m):
            w=j/m*ln/(hgt+tail*.6);v=n_(v+np.array([0,-.10-.42*w,-.16*flow*(1-w)])*(ln/(hgt+tail)+.25)*1.1);p_=p_+v*ln/m;s_=B1.tree().find_nearest(tuple(p_));g=(p_-np.array(s_[0]))@np.array(s_[1])
            if p_[1]<1.50 and g<.06:p_=p_+np.array(s_[1])*(.06-g)
            path.append(p_+[np.sin(j*.8+i)*.0025,0,0])
        if i%3==1:core.append(np.array(path)*[.3,1,1])
        u=np.linspace(0,1,len(path));R=rad*r.uniform(.8,1.25)*np.interp(u,[0,.15,.6,.88,1],[.7,1.1,1.25,.8,.12]);X,F,U,N=tube(np.array(path),R,5,lambda a,b:.2*np.cos(b*3),flat=.6);wg=between_bones(X,['crest_1','crest_2','crest_3']);near=smooth(np.linalg.norm(X-o,axis=1),.05,.16)[:,None];wg=wg*near;wg[:,P.B.index('head')]+=1-near[:,0];FG.put('silk|hair',X,F,U*[.8,1.4]+r.random(2),wg,tone*r.uniform(.8,1.3)*(.8+.45*U[:,1:2]),N)
    K_=np.array(core);K_=nd.gaussian_filter(K_,(1,0,0));a,b=K_.shape[:2];X=K_.reshape(-1,3);F=np.array([q for i in range(a-1) for j in range(b-2) for q in ((i*b+j,i*b+j+1,i*b+b+j),(i*b+j+1,i*b+b+j+1,i*b+b+j))]);wg=between_bones(X,['crest_1','crest_2','crest_3']);near=smooth(np.linalg.norm(X-np.repeat(K_[:,:1],b,1).reshape(-1,3),axis=1),.05,.16)[:,None];wg=wg*near;wg[:,P.B.index('head')]+=1-near[:,0]
    for sg in (1,-1):N=np.tile([sg*1.,0,0],(len(X),1));fc=np.cross(X[F[:,1]]-X[F[:,0]],X[F[:,2]]-X[F[:,0]])[:,0].sum()*sg;FG.put('silk|hair',X+[sg*.003,0,0],F if fc>0 else F[:,::-1],np.c_[np.repeat(np.arange(a),b)*.09,np.tile(np.linspace(0,1,b),a)*1.4],wg,tone*.62,N)      # a dark core, so no daylight shows between the strands
if GOLD:crest(33,.105,.62,G_(196,46,36),.40,.80,.0086)
else:crest(33,.085,.24,G_(190,44,36),.30,.82,.0080)
# ------------------------------------------------------------------ the cloak: hung from his shoulders by the simulation, moved by four chains of four
CT={2:(CREAM,RED),3:(G_(156,32,30),G_(240,196,110))}[STAR];cb=[(0,.03,'solid'),(.76,.775,'line'),(.785,.86,'stars' if GOLD else 'diamonds'),(.87,.885,'line'),(.895,.955,'steps'),(.96,.985,'solid')]
weave(FG.tag+'-cloak',1024,1024,cb,CT[0],CT[1],G_(52,30,40) if not GOLD else G_(90,24,26),seed=6,tex=FG.tex,name='cloak',rep=26,border=[(0,.018,'solid'),(.026,.078,'diamonds'),(.086,.094,'solid')],wear=.35,fray=.012,size=640);FG.tex['cloak']['lift']=.10
def cloak(nU=54,nV=46,length=1.12):
    r=np.random.default_rng(2);u=np.linspace(0,1,nU);tr=B1.tree();xs=np.interp(u,[0,.10,.5,.9,1],[.205,.185,0,-.185,-.205]);zs=np.interp(u,[0,.10,.25,.5,.75,.9,1],[.050,-.010,-.10,-.13,-.10,-.010,.050] if GOLD else [.075,.0,-.10,-.13,-.12,-.09,-.07]);top=[]
    for x,z in zip(xs,zs):
        h=tr.ray_cast((x,1.8,z),(0,-1,0),1.);y=h[0][1] if h[0] is not None else 1.40;top.append([x,min(y,1.50),z])
    top=nd.gaussian_filter1d(np.array(top),2.2,axis=0,mode='nearest')
    for i,p in enumerate(top):q=tr.find_nearest(tuple(p));c,no=np.array(q[0]),np.array(q[1]);top[i]=c+no*(.036 if GOLD else .030)
    top=nd.gaussian_filter1d(top,1.5,axis=0,mode='nearest');X=[]
    for v in np.linspace(0,1,nV):
        d=v*length;fold=np.sin(u*2*np.pi*5.5+.6*np.sin(u*9))*.030*smooth(v,.02,.4);p=top.copy();p[:,1]-=np.maximum(0,d-.05)*.985;bk=smooth(v,0,.12);p[:,2]=p[:,2]*(1-bk)+np.minimum(p[:,2],-.17-.05*v)*bk-.02*bk+fold;p[:,0]*=1+(.42 if GOLD else .50)*v;X.append(p)
    X=np.array(X).reshape(-1,3);F=np.array([q for i in range(nV-1) for j in range(nU-1) for q in ((i*nU+j,i*nU+nU+j,i*nU+j+1),(i*nU+j+1,i*nU+nU+j,i*nU+nU+1+j))]);vc=np.repeat(np.linspace(0,1,nV),nU);uc=np.tile(u,nV);cf=body.F[V[body.F][:,:,1].max(1)<1.62];k=kilt_shell=np.array([1.]);col_=V+body.N*.028;X=drape(X,F,(vc<.03)*1.,[(col_,cf)],frames=30,thick=.008,stiff=8.);N=normals(X,F)
    if N[:,2].sum()>0:F=F[:,::-1];N=-N
    W=np.zeros((len(X),len(P.B)));bx=np.array([[J[f'cloak_{i}_{q}'] for q in (1,2,3,4)] for i in range(4)]);xt=np.interp(uc,[.0,.12,.38,.62,.88,1],[0,0,1,2,3,3]);i0=np.clip(np.floor(xt).astype(int),0,2);t=xt-i0;t=t*t*(3-2*t);hy=X[:,1];ys=bx[0,:,1]
    for i,wt in ((i0,1-t),(i0+1,t)):
        for q in range(4):
            hi=1 if q==0 else smooth(-hy,-(ys[q]+.07),-(ys[q]-.07));lo=0 if q==3 else smooth(-hy,-(ys[q+1]+.07),-(ys[q+1]-.07));W[np.arange(len(X)),[P.B.index(f'cloak_{z}_{q+1}') for z in i]]+=wt*hi*(1-lo)
    tw=smooth(vc,.02,.14);near=tr.find_nearest;Wt=np.zeros_like(W);kd=cKDTree(V[np.unique(body.F)]);Wt=P.W[np.unique(body.F)][kd.query(X)[1]];Wt=np.c_[Wt,np.zeros((len(X),W.shape[1]-Wt.shape[1]))] if Wt.shape[1]<W.shape[1] else Wt;W=W*tw[:,None]+Wt*(1-tw[:,None]);FG.put('silk|cloak',X,F,np.c_[uc,vc],W,np.ones(3),N)
    g=X.reshape(nV,nU,3);w=W.reshape(nV,nU,-1);n=N.reshape(nV,nU,3);SM.bead(g[0]+n[0]*.004,.011,'silk|leather',CT[0]*.85,w[0],9,False,twist=0);return g,w,n
CG,CW,CN=cloak()
def brooch(at,no,wt,r=.030):
    SM.lathe([(-.004,r),(.004,r),(.008,r*.86),(.006,r*.74),(.009,r*.5),(.016,r*.34),(.018,0)],at,no,'metal|metal',wt,METAL*1.05,28)
fa=B1.tree().find_nearest((.135,1.445,.12));fa=np.array(fa[0]);fn_=n_(np.array([.25,.55,.8]));wl=np.repeat(((FG.bone('spine_03',1)*.6+FG.bone('arm_L_collar',1)*.4)),1,0)
def roll(a,b,mid,r=.017,n=22,tone=CT[0]):   # the gathered edge of the cloak, brought forward to its pin
    C=[]
    for t in np.linspace(0,1,n):
        p=(1-t)**2*np.array(a)+2*t*(1-t)*np.array(mid)+t*t*np.array(b);q=B1.tree().find_nearest(tuple(p));c,no=np.array(q[0]),np.array(q[1]);s_=(p-c)@no;C.append(p+no*max(0,.036-s_))
    C=np.array(C);kd=cKDTree(V[np.unique(body.F)]);X,F,U,N=tube(C,r*np.interp(np.linspace(0,1,n),[0,.2,.8,1],[.8,1.1,1.,.6]),12,lambda q,a:.16*np.cos(a*4+q*5));FG.put('silk|leather',X,F,U*[2,3],P.W[np.unique(body.F)][kd.query(X)[1]],tone*.92,N);return C
wn=lambda p:P.W[[np.unique(body.F)[cKDTree(V[np.unique(body.F)]).query(p)[1]]]]
if GOLD:
    for sg in (1,-1):
        e=CG[0,0 if sg>0 else -1];C=roll(e,(sg*.118,1.432,.165),(sg*.17,1.50,.12));p=C[-1];q=B1.tree().find_nearest(tuple(p));no=np.array(q[1]);brooch(p+no*.012,no,wn(p),.027)
else:
    C=roll(CG[0,0],(.120,1.425,.17),(.17,1.50,.13));p=C[-1];q=B1.tree().find_nearest(tuple(p));no=np.array(q[1]);brooch(p+no*.014,no,wn(p),.036);roll(p,CG[0,-1],(-.02,1.47,.15),r=.012)
# ------------------------------------------------------------------ in his left hand at two stars: the curved sword
def ribbon(x,y,pts,wid):
    pts=np.array(pts);o=np.full_like(x,9.)
    for a,b,wa,wb in zip(pts[:-1],pts[1:],wid[:-1],wid[1:]):
        d=b-a;t=np.clip(((x-a[0])*d[0]+(y-a[1])*d[1])/(d@d),0,1);o=np.minimum(o,np.hypot(x-a[0]-d[0]*t,y-a[1]-d[1]*t)-(wa+(wb-wa)*t))
    return o
if not GOLD:
    at2=HL['at'];gx,fx=HL['g'],HL['f'];sx=bez([(0,.10),(0,.20),(.005,.27)],8);cv=np.array([[.085+.125*np.cos(a),.375+.135*np.sin(a)] for a in np.linspace(np.pi*1.22,np.pi*.18,26)]) if False else None
    line=np.vstack([bez([(0,.05),(0,.16),(.0,.24)],8),bez([(.004,.26),(.10,.33),(.118,.46),(.060,.585),(-.035,.655)],26)]);wd=np.r_[np.full(8,.0125),np.interp(np.linspace(0,1,26),[0,.1,.35,.7,1],[.016,.029,.042,.035,.002])]
    pl=lambda p:at2+p[:,0:1]*fx+p[:,1:2]*gx+p[:,2:3]*np.cross(fx,gx);SM.flat(lambda x,y:ribbon(x,y,line,wd),(-.06,.04,.17,.68),.0062,.0060,.55,pl,'metal|metal','sword',METAL*1.04,edge=.011,edgetone=G_(255,232,190));SM.tube(at2+np.linspace(-.075,.060,16)[:,None]*gx,np.interp(np.linspace(0,1,16),[0,.15,.5,.9,1],[.017,.0135,.0125,.0130,.017]),'silk|leather','sword',LEATHER,12,uv=(1,2))
    SM.lathe([(-.012,.012),(-.008,.021),(.0,.024),(.008,.019),(.014,.012)],at2+gx*.064,gx,'metal|metal','sword',METAL,18);SM.lathe([(-.022,0),(-.016,.016),(-.004,.023),(.008,.018),(.012,.013)],at2-gx*.078,gx,'metal|metal','sword',METAL,18)
# ------------------------------------------------------------------ three stars: the axe whose blade comes out of a lion's open mouth
if GOLD:
    from skimage.measure import marching_cubes;import fast_simplification as fs
    shaft(-.17,SH,.0118);top=SH+.005
    def ell(q,c,r):k=np.linalg.norm((q-np.array(c))/np.array(r),axis=-1);return (k-1)*min(r)
    def capsule(q,a,b,ra,rb):a,b=np.array(a),np.array(b);d=b-a;t=np.clip(((q-a)@d)/(d@d),0,1);return np.linalg.norm(q-a-t[...,None]*d,axis=-1)-(ra+(rb-ra)*t)
    st_=.0032;gx_,gy_,gz_=[np.arange(a,b,st_) for a,b in ((-.085,.125),(-.085,.095),(-.066,.066))];q=np.stack(np.meshgrid(gx_,gy_,gz_,indexing='ij'),-1);qa=q*[1,1,1];qa[...,2]=np.abs(q[...,2]);m=join_
    head_=ell(qa,(.0,.008,0),(.052,.050,.044));mz=capsule(qa,(.03,.022,0),(.098,.020,0),.026,.019);chk=ell(qa,(.040,.004,.024),(.030,.024,.018));jaw_=capsule(qa,(.015,-.030,0),(.084,-.052,0),.019,.0125);brow=capsule(qa,(.036,.047,.012),(.044,.040,.032),.0085,.007);nose=ell(qa,(.109,.029,0),(.012,.010,.014));ear=ell(qa,(-.008,.056,.034),(.012,.017,.010));d=m(m(m(head_,mz,.016),chk,.014),jaw_,.012);d=m(m(d,brow,.007),nose,.005);d=np.maximum(d,-capsule(qa,(.034,-.014,0),(.13,-.018,0),.0135,.019));d=np.maximum(d,-ell(qa,(.056,.035,.026),(.0085,.0065,.008)));d=np.minimum(d,ell(qa,(.054,.034,.0225),(.0075,.0065,.0065)));d=m(d,ear,.004);d=np.maximum(d,-ell(qa,(.0,.058,.038),(.007,.010,.007)));an=np.arctan2(q[...,1]-.0,qa[...,2]);man=ell(qa,(-.024,-.004,0),(.046,.066,.056))+.0045*np.sin(an*11+q[...,0]*70)+.002*np.sin(an*23);d=m(d,man,.007)
    for tx,ty,tl in ((.092,.010,-.018),(.078,.006,-.009),(.084,-.040,.017),(.070,-.034,.009)):d=np.minimum(d,capsule(qa,(tx,ty,.0125),(tx+.002,ty+tl,.0115),.0042,.0008))
    d=np.maximum(d,-(np.hypot(q[...,0]+.012,q[...,2])-.0105));v_,f_,_,_=marching_cubes(d,0,spacing=(st_,)*3);v_=v_+[gx_[0],gy_[0],gz_[0]];v_,f_=fs.simplify(v_.astype('f4'),f_.astype('i4'),target_count=5600);bas=np.stack([axf,axg,np.cross(axf,axg)],1);o_=at+axg*top;X=v_@bas.T+o_;f_=orient(X,f_);cav=np.clip(1-np.hypot((v_[:,0]-.06)/.05,(v_[:,1]+.014)/.02),0,1)[:,None];FG.put('metal|metal',X,f_,v_[:,:2]*9,'axe',PLATE*(1-.55*cav))
    # the blade: a great crescent, its cutting edge full of storm light
    cr=lambda x,y:np.maximum(np.maximum(np.hypot(x-.060,y+.016)-.176,-(np.hypot(x+.012,y+.016)-.148)),-(x-.040));nk=lambda x,y:np.maximum(np.abs(y+.016)-(.012+.25*np.maximum(x-.09,0)),np.maximum(x-.17,.055-x));bl=lambda x,y:join_(cr(x,y),nk(x,y),.014);pl=lambda p:o_+p[:,0:1]*axf+p[:,1:2]*axg+p[:,2:3]*np.cross(axf,axg);SM.flat(bl,(.02,-.21,.25,.18),.0058,.0070,.6,pl,'metal|metal','axe',PLATE,edge=.016,edgetone=G_(255,246,226))
    aa=np.linspace(-1.32,1.32,60);E_=np.c_[.060+.176*np.cos(aa),-.016+.176*np.sin(aa),0*aa];SM.bead(pl(E_),.0052,'silk|storm',STORM,pick('axe',60),5,False);E2=np.c_[.060+.150*np.cos(aa*.86),-.016+.150*np.sin(aa*.86),0*aa]
    for z in (.0078,-.0078):SM.bead(pl(E2+[0,0,z]),.0022,'silk|storm',STORM,pick('axe',60),5,False)
# ------------------------------------------------------------------ three stars: the gate he guards, broken in two, standing from his back
if GOLD:
    nzg=Noise(31);rg=np.random.default_rng(5)
    def block(c0,c1,sd0,sd1,wd,dp,seed,jag=0.):   # one course of the gate: a split stone, its faces dressed, its corners knocked about
        r=np.random.default_rng(seed);n=(7,5,5);S_=np.stack(np.meshgrid(*[np.linspace(-1,1,k) for k in n],indexing='ij'),-1);idx=np.arange(np.prod(n)).reshape(n);F=[]
        for ax_ in range(3):
            for e in (0,-1):
                s_=np.take(idx,e,ax_);a,b,c,d=s_[:-1,:-1].ravel(),s_[1:,:-1].ravel(),s_[1:,1:].ravel(),s_[:-1,1:].ravel();F+=[np.c_[a,b,c],np.c_[a,c,d]]
        F=np.vstack(F);s_=S_.reshape(-1,3);k=1-.05*(np.sort(np.abs(s_),1)[:,1:2]>.95)-.05*(np.abs(s_).min(1,keepdims=True)>.95);t=(s_[:,2:3]*k*.96*.5+.5);C=c0+(c1-c0)*t;sd=n_(sd0+(sd1-sd0)*t);X=C+sd*(s_[:,0:1]*k*wd*.5)+np.array([0,0,1.])*(s_[:,1:2]*k*dp*.5)
        if jag:X+=(c1-c0)*(smooth(s_[:,2:3],.4,1)*(jag*(.75*np.where(seed>9,-1,1)*s_[:,0:1]+.6*nzg(s_*[1,1,0]+seed,.9)[:,None])))
        X+=n_(X-C)*(.0060*nzg(X,14,2)+.0032*nzg(X,40))[:,None];F=orient(X,F);T=X[F];fn=n_(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]));N=n_(np.repeat(fn,3,0)*.6+normals(X,F)[F.ravel()]*.5);U=np.stack([X[:,0]*.9+X[:,2]*.9,X[:,1]*.9],1)*3.4+seed*.37;edge=smooth(np.sort(np.abs(s_),1)[:,1],.72,1.)[:,None];tone=G_(196,186,166)*r.uniform(.90,1.06)*(1+.16*edge);FG.put('silk|stone',T.reshape(-1,3),np.arange(len(T)*3).reshape(-1,3),U[F.ravel()],'gate',tone[F.ravel()],N);return X
    for sg,cut_,m in ((1,1.,7),(-1,.80,6)):
        path=bez([(sg*.15,1.02,-.30),(sg*.46,1.16,-.33),(sg*.64,1.56,-.34),(sg*.60,2.00,-.33),(sg*.30,2.36,-.31)],60)[:int(60*cut_)];k=tidy(path);ts=np.linspace(0,1,m+1);g_=lambda t:np.array([np.interp(t*k[-1],k,path[:,i]) for i in range(3)]);tn=lambda t:n_(g_(min(1,t+.03))-g_(max(0,t-.03)));sdv=lambda t:n_(np.cross(tn(t),[0,0,1.]))*sg;out_=[]
        for i in range(m):
            w=np.interp(i/m,[0,.3,1],[.120,.165,.150]);block(g_(ts[i]),g_(ts[i+1]),sdv(ts[i]),sdv(ts[i+1]),w,.115,i+10*(sg>0),jag=.42 if i==m-1 else 0)
        # storm light runs in a groove along the outer edge, and leaks through the joints
        TT=np.linspace(.03,.95,70);E_=np.array([g_(t)+sdv(t)*(np.interp(t,[0,.3,1],[.060,.0825,.075])-.006+.003*np.sin(t*60)) for t in TT]);SM.bead(E_,.0105,'silk|storm',STORM,pick('gate',70),5,False)
        for i in range(1,m):
            c=g_(ts[i]);s_=sdv(ts[i]);w=np.interp(i/m,[0,.3,1],[.060,.0825,.075]);SM.bead(np.array([c+s_*w*x_+[0,0,.058] for x_ in np.linspace(-.5,.93,10)]),.0048,'silk|storm',STORM,pick('gate',10),6,False)
        for i in range(m-1):     # carved on each course: a guilloche ring, the way the lions of the gate wear them
            t=(ts[i]+ts[i+1])/2;c=g_(t);SM.lathe([(-.004,.044),(.007,.043),(.009,.038),(.002,.034),(.002,.022),(.009,.017),(.011,.008),(.010,0)],c+[0,0,.056],[0,0,1],'silk|stone','gate',G_(210,200,180),14)
    # held by two bronze arms to the plate on his back
    SM.lathe([(0,.075),(.010,.075),(.016,.066),(.012,.050),(.020,.030),(.024,0)],[0,1.30,-.185],[0,0,-1],'metal|metal','gate',PLATE,32)
    for sg in (1,-1):C=bez([(sg*.03,1.30,-.20),(sg*.16,1.28,-.27),(sg*.33,1.20,-.33)],16);SM.tube(C,np.full(16,.015),'metal|metal','gate',PLATE,10)
