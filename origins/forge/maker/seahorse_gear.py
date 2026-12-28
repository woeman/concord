# What the Sea-horse wears: a bronze strap at two stars, a ship's painted prow at three. Run from inside seahorse.py.
def between_(Q,f):return Q.cut(f(Q.V))
def rosette(c,n,s,W,mat,tone):
    n=n_(n);SM.lathe([(0,.030*s),(.006*s,.031*s),(.010*s,.026*s),(.006*s,.021*s),(.006*s,.015*s),(.013*s,.012*s),(.017*s,.006*s),(.018*s,0)],c,n,mat,W,tone,14)
TB=body_.tree()
if STAR==2:
    slope=lambda V:V[:,1]-(1.015+.42*(.45-V[:,2]));
    Q=body_.part((np.abs(slope(bv))<.16)&(bv[:,1]>.8)).finer(1);hw=.060;Q=between_(Q,lambda V:hw-slope(V));Q=between_(Q,lambda V:hw+slope(V));SM.shell(Q,'metal|metal',BRONZE*.82,.014,.010,9,rim=.010,rimtone=GOLD*.95)
    ang=np.linspace(0,2*np.pi,27)[:-1]
    for i,a in enumerate(ang):
        d=np.array([np.sin(a),0,np.cos(a)]);c=np.array([0,1.12,.20]);
        for _ in range(4):
            h=TB.ray_cast(tuple(c+d*.8),tuple(-d),.8)
            if h[0] is None:break
            x=np.array(h[0]);c=np.array([0,1.015+.42*(.45-x[2]),.20])
        if h[0] is None or i==0:continue
        nn=np.array(h[1]);w=bw[cKDTree(bv).query(x)[1]];rosette(x+nn*.013,nn,1.35 if i%2 else .85,w,'metal|metal',GOLD if i%2 else BRONZE)
    # the great disc on his breast: a sun of twelve rays
    h=TB.ray_cast((0,1.0,.95),(0,0,-1),.9);c=np.array(h[0])+[0,-.012,.014];nn=n_(np.array(h[1])*[0,1,1]+[0,.12,.5]);W=FG.bone('chest',1)
    SM.lathe([(-.02,.100),(.004,.112),(.014,.112),(.020,.104),(.014,.095),(.009,.090),(.009,.050),(.016,.046),(.020,.038),(.014,.032),(.020,.024),(.030,.014),(.033,0)],c,nn,'metal|metal',W,GOLD,36)
    u=np.array([1.,0,0]);v=np.cross(nn,u)
    for i in range(16):a=i*np.pi/8;o=np.cos(a)*u+np.sin(a)*v;X,F,U,N=tube(bez([c+o*.050+nn*.010,c+o*.07+nn*.020,c+o*.090+nn*.010],5),np.array([.004,.0085,.010,.008,.004]),6);FG.put('metal|metal',X,F,U*3,W,BRONZE*1.1,N)
    for i in range(24):a=i*np.pi/12;o=np.cos(a)*u+np.sin(a)*v;b,bq=boss(.0065,14,1.);FG.put('metal|metal',b+c+o*.104+nn*.018,bq,None,W,GOLD)
    # down between his legs to a girth behind the elbows
    g=lambda V:V[:,2]-(.005-.16*(V[:,1]-.9));Q=body_.part((np.abs(g(bv))<.12)&(bi[u_]<at(-.2))).finer(1);Q=between_(Q,lambda V:.036-g(V));Q=between_(Q,lambda V:.036+g(V));Q=between_(Q,lambda V:1.06-V[:,1]);SM.shell(Q,'metal|metal',BRONZE*.80,.012,.008,9,rim=.009,rimtone=GOLD*.9)
    Q=body_.part((np.abs(bv[:,0])<.10)&(bv[:,1]<.97)&(bv[:,2]>-.02)&(np.abs(bv[:,0])<.09)).finer(1);w_=lambda V:.026-np.abs(V[:,0]);Q=between_(Q,w_);Q=between_(Q,lambda V:.95-V[:,1]);SM.shell(Q,'metal|metal',BRONZE*.80,.012,.008,9,rim=.008,rimtone=GOLD*.9)
if STAR==3:
    def hull(p):
        q=fold(p);d=join(ell(q,(0,.94,.14),(.335,.365,.420)),body(p)-f4(.020),.05);return join(d,path(q,[(0,.62,.36),(0,.76,.50),(0,.96,.570),(0,1.16,.565)],[.030,.034,.034,.030]),.075)
    hv_,hf_=mesh(hull,(-.44,.40,-.42),(.44,1.42,.70),.010,16000);Q=Surface(hv_,hf_,np.repeat(FG.bone('chest',1),len(hv_),0));phi=lambda V:np.arctan2(np.abs(V[:,0]),V[:,2]-.10)
    top=lambda V:1.115+.30*np.clip(.50-V[:,2],-1,1);bot=lambda V:(lambda a:.685+.225*smooth(a,.22,.85)-.62*smooth(a,1.55,2.15))(phi(V));rear=lambda V:V[:,2]+.150-.20*(V[:,1]-.9)
    for f in (lambda V:top(V)-V[:,1],lambda V:V[:,1]-bot(V),rear):Q=between_(Q,f)
    # one painting for the hull: blue planks, a watching eye each side, red rails with gold leaf
    V,F=Q.V,Q.F;use=np.unique(F);k=np.zeros(len(V),int);k[use]=range(len(use));V,F,NQ=V[use],k[F],Q.N[use];n=1024;m,i,uv=unwrap(V,F,n);R_,ok=spread(raster(uv,i,np.c_[V[m],NQ[m]].astype('f4'),n));p=R_[...,:3].reshape(-1,3).astype(float);x,y,z=np.abs(p[:,0]),p[:,1],p[:,2];a=phi(p);t=(top(p)-y);b=y-bot(p);hgt=np.zeros(len(p))
    BL,RD,GD,CR=G_(38,62,98),G_(132,40,24),G_(206,146,62),G_(226,214,188)
    s=np.where(a<1.4,a*.36,a*.36);c=np.ones((len(p),3))*BL;pl=(t+.10*s)/.052;pf=np.abs(pl-np.round(pl));grain=N1(p*[4,40,4],1.);c=c*(1+.12*grain+.10*(np.mod(np.floor(pl+.5),2)-.5)+.08*N2(p,24))[:,None];seam=np.exp(-(pf/.05)**2);c*=(1-.55*seam)[:,None];hgt-=.0035*seam
    def band(on,col,cell,off):      # a rail with a running scroll in gold
        global c,hgt
        w=on;u_c=(s*1.+x*0)/cell;f=(u_c%1-.5)*2;g=off;rr=np.hypot(f,g);sp_=np.abs(((rr*2.6-np.arctan2(g*np.where(np.floor(u_c)%2,1,-1),f)/6.283)%1)-.5)<.17;go=(sp_&(rr<.92))*1.;go=nd.gaussian_filter(go.reshape(n,n),.8).ravel();c=np.where(w[:,None],col*(1+.10*N2(p,30))[:,None]*(1-go[:,None])+GD*go[:,None],c);hgt=np.where(w,.003*go,hgt)
    band(t<.085,RD,.085,(t-.0425)/.0425);lowb=(b<.105)&(a<1.75);band(lowb,RD,.10,(b-.0525)/.0525);band(rear(p)<.075,RD*.8,.09,(rear(p)-.0375)/.0375)
    for q_,w_ in ((t-.088,.005),(b-.108,.005),(rear(p)-.078,.004)):l=np.exp(-(q_/w_)**4);c=c*(1-l[:,None])+GD*l[:,None];hgt+=.004*l
    ex=(s-.292)/.128;ey=(y-(1.022)-.05*(s-.292))/.058;lid=1-ex**2;ed=np.where(np.abs(ex)<1,(np.clip(lid,0,1)**.8-np.abs(ey)),-1-np.abs(ex)+1);ed=np.where(np.abs(ex)<1,ed,-1.);white=smooth(ed,0,.10);ro=np.hypot(ex*.128,ey*.058)/.050;iris=1-smooth(ro,.92,1.0);pup=1-smooth(ro,.42,.50);gleam=np.exp(-(((ex*.128+.016)/.009)**2+((ey*.058-.016)/.009)**2)**2)
    rim=(smooth(ed,-.34,-.26)*(1-white));c=c*(1-rim[:,None])+RD*1.15*rim[:,None];c=c*(1-white[:,None])+CR*(1-.25*smooth(N1(p,14),.4,1.2))[:,None]*white[:,None];c=c*(1-(iris*white)[:,None])+(G_(112,116,112)*(1.15-.5*smooth(ro,.5,1.))[:,None])*(iris*white)[:,None];rg=np.exp(-((ro-.95)/.07)**2)*white;c*=(1-.75*rg)[:,None];c=c*(1-(pup*white)[:,None]*.95)+(gleam*white)[:,None]*.8;hgt+=.006*white*0
    chip=smooth(N1(p,7)+.7*N2(p,17)+.4*N3(p,40),1.25,1.55)*(1-.8*white);c=c*(1-chip[:,None])+G_(112,74,42)*(1+.25*grain)[:,None]*chip[:,None];hgt-=.0025*chip;c*=(1-.35*smooth(-t+.0,-.02,.0)-.0)[:,None]*(1-.18*smooth(N2(p,5),0,1.2))[:,None]
    save(np.clip(c,0,1).reshape(n,n,3),tg+'prow-c.png');save(height_normal(hgt.reshape(n,n),R_[...,:3],1.),tg+'prow-n.png');FG.tex['prow']=dict(c=tg+'prow-c.png',n=tg+'prow-n.png',rough=.44,metal=0,size=640,bumps=512);FG.put('silk|prow',V[m],i,uv,FG.bone('chest',1),np.ones(3),NQ[m])
    for L in Q.loops:SM.bead(Q.V[L],.0135,'metal|metal',GOLD,np.repeat(FG.bone('chest',1),len(L),0),8)
    W=FG.bone('chest',1);TH=bvh(hv_,hf_)
    def onhull(s_,y_,m):      # the place on the hull at this turn and height
        a=s_/.36;d=np.array([m*np.sin(a),0,np.cos(a)]);o=np.array([0,y_,.10]);h=TH.ray_cast(tuple(o+d*.9),tuple(-d),.9);return np.array(h[0]),np.array(h[1])
    for m in (1,-1):      # a raised rim round each eye
        L=[]
        for t_ in np.linspace(0,2*np.pi,49):e_=np.cos(t_);w=np.sign(np.sin(t_))*(max(0,1-e_**2)**.8+.12)*.058;q=onhull(.292+.140*e_,1.022+.05*.128*e_+w*(1 if abs(np.sin(t_))>1e-6 else 0),m);L.append(q[0]+q[1]*.004)
        SM.bead(np.array(L),.0085,'metal|metal',GOLD,np.repeat(W,len(L),0),6,True)
    # the stem: a gold-bound timber up the front, ending in a double scroll
    F_=[];
    for y_ in np.linspace(.655,1.13,12):h=TH.ray_cast((0,y_,1.2),(0,0,-1),1.);F_.append(np.array(h[0]))
    F_=np.array(F_);e=F_[-1]
    C=np.vstack([F_+[0,0,.012],bez([e+[0,.02,.014],e+[0,.09,.02],e+[0,.16,.03]],5)[1:]]);C=curve(C[::2],30)
    def plank(C,w,h,mat,tone):      # a squared timber along a line in the middle plane
        T=n_(np.gradient(C,axis=0));X_=np.array([1.,0,0]);o=np.cross(X_,T);X=[];N=[];U=[];w=np.broadcast_to(w,(len(C),));h=np.broadcast_to(h,(len(C),));cs=[(-1,-1),(-1,.6),(-.7,1),(-.3,1),(-.2,.75),(.2,.75),(.3,1),(.7,1),(1,.6),(1,-1)]
        for i in range(len(C)):
            for a,b in cs:X.append(C[i]+X_*a*w[i]*.5+o[i]*b*h[i]*.5);U.append(((a+b)*w[i]*8,i*.12))
        k=len(cs);X=np.array(X);F=np.array([q for i in range(len(C)-1) for j in range(k-1) for q in ((i*k+j,i*k+j+1,i*k+k+j),(i*k+j+1,i*k+k+j+1,i*k+k+j))]);N=normals(X,F);cc=np.repeat(C,k,0)
        if ((X-cc)*N).sum()<0:F=F[:,::-1];N=-N
        FG.put(mat,X,F,np.array(U),W,tone,N);return o
    o=plank(C,np.interp(np.linspace(0,1,30),[0,.2,.8,1],[.050,.074,.074,.066]),.056,'metal|metal',GOLD*.92);sg=np.sign(o[-1][2]) or 1
    for z_s,s_,r0 in ((1,1.,.066),(-1,.62,.050)):      # one scroll rolls forward, a smaller one back
        c=C[-1]+[0,.030,z_s*r0*.92];th=np.linspace(0,2*np.pi*1.75,34);R=r0*(1-.80*th/th[-1]);S__=np.stack([np.zeros(34),c[1]+R*np.sin(th),c[2]-z_s*R*np.cos(th)],1);plank(S__,.072*s_+.012,np.linspace(.034,.018,34),'metal|metal',GOLD)
        for m in (1,-1):SM.lathe([(0,.016),(.008,.016),(.014,.010),(.017,0)],c+[m*.034*s_,0,0],(m,0,0),'metal|metal',W,GOLD*1.05,12)
    for y_ in (.70,.90,1.11):h=TH.ray_cast((0,y_,1.2),(0,0,-1),1.);c=np.array(h[0])+[0,0,.012];SM.bead(np.array([c+[-.050,0,-.012],c+[-.046,0,.030],c+[0,0,.044],c+[.046,0,.030],c+[.050,0,-.012]]),.013,'metal|metal',GOLD,np.repeat(W,5,0),8,False)
now('geared')
