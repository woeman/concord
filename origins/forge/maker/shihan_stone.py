# What stands with the Warrior of Shihan: the slab he is half out of, the stone hawk at his heel, and the slab broken into two wings (run by shihan.py)
def inside(p,Q):      # how far outside a drawn outline each place is; less than nothing within it
    Q=np.asarray(Q,float);d=np.full(len(p),9.);s=np.zeros(len(p),bool)
    for i in range(len(Q)):
        a,b=Q[i-1],Q[i];e=b-a;w=p-a;t=np.clip((w@e)/(e@e),0,1);d=np.minimum(d,np.linalg.norm(w-t[:,None]*e,axis=1));c=(a[1]<=p[:,1])!=(b[1]<=p[:,1]);x=a[0]+(p[:,1]-a[1])*e[0]/(e[1] if abs(e[1])>1e-9 else 1e-9);s^=c&(p[:,0]<x)
    return np.where(s,-d,d)
def broken(Q,zc,th,seed,cell=.26,deep=.050,lean=lambda p:0.):      # a slab of basalt as it comes out of the ground: flat scars at odd angles, sharp where they meet
    r=np.random.default_rng(seed);lo,hi=Q.min(0)-.1,Q.max(0)+.1;c=thinned(r.uniform(lo,hi,(1500,2)),cell,seed);c2=thinned(r.uniform(lo,hi,(3000,2)),cell*.45,seed);tr,t2=cKDTree(c),cKDTree(c2);k=r.normal(size=(2,len(c),3))*[.42,.13,.13];k2=r.normal(size=(2,len(c2),3))*[.13,.10,.10]
    def f(p):
        xy=p[:,:2]+.03*np.stack([NZ[1](p,5.,2),NZ[2](p,5.,2)],-1);o=inside(p[:,:2]+.016*np.stack([NZ[2](p+3,7.,2),NZ[1](p+5,7.,2)],-1),Q);i=tr.query(xy)[1];j=t2.query(xy)[1];z=p[:,2]-zc-lean(p);sd=(z<0).astype(int);q=k[sd,i];w=k2[sd,j];rel=deep*(q[:,0]+((xy-c[i])*q[:,1:]).sum(1)*3)+deep*.45*(w[:,0]+((xy-c2[j])*w[:,1:]).sum(1)*5);t_=th*(.60+.40*smooth(-o,.0,.22));zz=np.abs(z)-t_/2-rel+.004*NZ[3](p,30.);oo=o+.35*deep*k[0,i,1]*2+.5*np.maximum(np.abs(z)-th*.25,0);return -join(-zz,-oo,.012)*.85
    return f
def stonepaint(V,F,N,gap,strong,wide,n=14,k=.012,hollow=None):
    Sh=shapeof(V,F,N,n,k);cr=Craze(V,gap,3,.8)
    def look(p,nr):
        d,_=cr(p);a,b=NZ[0](p+5,1.1,3),NZ[1](p+2,2.4,2);s=smooth(a+.35*b,*strong);C,h,g=basalt(p,nr,SEEN(p,None,Sh,V),(d,wide,s),0.,1.6);h=h+.0030*NZ[2](p,12.,3);up=smooth(nr[:,1]+.3*NZ[2](p,20.),.35,1.)[:,None];C=C*(1-.35*up)+G_(150,142,130)*.35*up
        dust=smooth(-p[:,1]+.06*NZ[1](p,8.),-.22,-.02)[:,None];C=C*(1-.40*dust)+G_(124,108,90)*.40*dust
        if hollow is not None:C=C*hollow(p)[:,None]
        return np.clip(C,0,1),h,g
    return look
def heap(bones,at,n,seed,size,spread):      # broken pieces lying at the foot
    r=np.random.default_rng(seed)
    for i in range(n):v,f=boss(1.,60,1.);u=n_(r.normal(size=(5,3)));q=np.minimum(1,(.62/np.maximum(v@u.T,.62)).min(1));s=size*r.uniform(.45,1.2);x=at[0]+r.normal()*spread[0];z=at[2]+r.normal()*spread[1];V=v*q[:,None]*[1.2,.75,1.]*s;V=V+[x,s*.30,z];T3=V[f];fn=n_(np.cross(T3[:,1]-T3[:,0],T3[:,2]-T3[:,0]));b=bones if isinstance(bones,str) else bones[int(x>0)];FG.put('silk|grain',T3.reshape(-1,3),np.arange(len(f)*3).reshape(-1,3),(T3.reshape(-1,3)[:,:2]+T3.reshape(-1,3)[:,2:])*4,b,ROCK*r.uniform(.8,1.15),n_(np.repeat(fn,3,0)*.75+normals(V,f)[f.ravel()]*.35))
if STAR==1:
    Q=(np.array([(70,215),(100,196),(152,190),(222,203),(292,240),(327,262),(331,330),(318,420),(335,560),(333,712),(62,712),(72,520),(60,440),(72,300)])-[208,712])*[.0042,-.00415];blk=broken(Q,-.215,.33,5);him=flesh(V0,MF,None,60000,.02)
    def hollow(p):      # the shape he came out of; above the belt it goes right through, so he is seen from behind too
        x=np.abs(p[:,0]);e=np.c_[x,p[:,1:]];h=him(p);h=np.where(np.abs(p[:,0])>.24,.2,h);h=join(h,cap(e,v3(.22,1.42,-.02),v3(.36,1.12,-.02),.10,.10),.06);h=join(h,cap(e,v3(.36,1.12,-.02),v3(.36,.86,.0),.10,.10),.06);h=join(h,cap(e,v3(.11,.9,-.02),v3(.16,.05,-.01),.13,.12),.06);h=join(h,ell(e,(0,1.68,-.01),(.17,.20,.19)),.05)-.022;return np.minimum(h,join(np.hypot(p[:,0]/.150,(p[:,1]-1.66)/.185)*.150-.150,inside(p[:,:2],np.array([(-.21,1.12),(.21,1.12),(.235,1.40),(.13,1.52),(-.13,1.52),(-.235,1.40)])),.05)+.006*NZ[2](p,8.))
    split=lambda p:p[:,0]-.03-.10*np.sin(p[:,1]*3.1+.6)-.035*np.sin(p[:,1]*9)-.02*NZ[1](p,6.,2)+.10*(p[:,2]+.2);VV=[];FF=[];NN=[];WW=[]
    for sg,b in ((1,'slab_a'),(-1,'slab_b')):
        sdf=lambda p:np.maximum(cut(blk(p),hollow(p),.018),sg*split(p)*.8+.003);v,f=carve(sdf,(Q[:,0].min()-.08,-.0,-.48),(Q[:,0].max()+.08,Q[:,1].max()+.08,.06),.0115,6500);FF.append(f+sum(map(len,VV)));VV.append(v);NN.append(facing(sdf,v,.006));WW.append(pick(b,len(v)))
    V,F,N,W=np.vstack(VV),np.vstack(FF),np.vstack(NN),np.vstack(WW);m,i,uv=coat(FG,'slab',V,F,W,N,stonepaint(V,F,N,.42,(.1,.9),.006,hollow=lambda p:1-.30*smooth(-hollow(p),-.05,.0)),2048,768,768,rough=.72,cav=22,es=256,q=84);FG.put('silk|slab',V[m],i,uv,W[m],np.ones(3),N[m]);heap(('slab_a','slab_b'),v3(0,0,-.10),16,3,.055,(.46,.10));now(f'slab {len(F)}')
if STAR==2:
    o=J['hawk'];e_=lambda p:np.c_[np.abs(p[:,0]),p[:,1:]]
    def bird(p):
        q=p-o;e=e_(q);d=join(ell(q,(0,.265,.012),(.082,.135,.088)),ell(q,(0,.20,-.02),(.066,.12,.075)),.04);d=join(d,cap(q,v3(0,.33,.02),v3(0,.405,.032),.062,.046),.035);d=join(d,ell(q,(0,.425,.040),(.047,.046,.056)),.018);d=join(d,cap(e,v3(.020,.442,.072),v3(.030,.440,.045),.010,.012),.012)
        w=join(ell(e,(.076,.275,-.018),(.030,.115,.082)),cap(e,v3(.066,.24,-.04),v3(.030,.075,-.135),.036,.012),.03);d=join(d,w,.008);d=join(d,cap(q*[.45,1,1],v3(0,.14,-.085),v3(0,.030,-.165),.020,.013),.02)
        b=join(cap(q,v3(0,.425,.085),v3(0,.412,.116),.017,.010),cap(q,v3(0,.412,.116),v3(0,.392,.121),.009,.003),.006);d=join(d,b,.006);d=join(d,cap(e,v3(.034,.16,.012),v3(.036,.06,.022),.040,.019),.02)
        for x,z in ((.036,.085),(.012,.070),(.062,.066)):d=join(d,cap(e,v3(.036,.030,.020),v3(x,.012,z),.017,.011),.008)
        return d
    v,f=carve(bird,o+[-.16,.001,-.22],o+[.16,.52,.16],.0055,4500);n=facing(bird,v);Sh=shapeof(v,f,n,12,.005);ck=Craze(v,.2,2)
    def plumes(p,nr):
        q=p-o;x=np.abs(q[:,0]);C,h,g=basalt(p,nr,SEEN(p,None,Sh,v),(np.full(len(p),1.),.002,np.zeros(len(p))),.4);wing=smooth(ell(e_(q),(.076,.255,-.03),(.034,.135,.095)),.012,.0)*(x>.05);back=np.maximum(wing,(q[:,2]<-.07)*1.);a=np.arctan2(q[:,0],q[:,2]);y=q[:,1]
        # small round feathers on the breast, long straight ones on the wing
        def rowed(u,v_):i=np.floor(v_);t=v_-i;k=(u+.5*(i%2))%1-.5;ed=t-(1-3.2*k*k);return np.where(ed<0,1-t*.6,.15),np.exp(-(ed/.13)**2),np.abs(k)
        h1,l1,_=rowed(a*3.4,-y*42);h2,l2,_=rowed(a*5.+y*2,-y*24);long_=np.abs(((q[:,2]*.75+y*.35)*52)%1-.5);l3=smooth(long_,.40,.5);low=smooth(-y,-.235,-.20);hw=h2*(1-low)+(1-l3)*low;lw=l2*(1-low)+l3*low;body=(y<.40)&(y>.09)
        hh=np.where(back>.5,hw,h1)*body;ll=np.where(back>.5,lw,l1)*body;h=h+.0022*hh-.0016*ll;C=C*(1-.42*ll)[:,None]*(1+.12*hh)[:,None];ex=np.hypot(np.hypot(x-.043,y-.432),(q[:,2]-.062));C=C*(1-.7*np.exp(-(ex/.0085)**4))[:,None]*(1+.4*np.exp(-((ex-.012)/.003)**2))[:,None];return np.clip(C,0,1),h,None
    m,i,uv=coat(FG,'hawk',v,f,None,n,plumes,1024,384,384,rough=.6,cav=60);hw=smooth(v[:,1],.355,.405)[:,None];W=pick('hawk',len(v))*(1-hw)+pick('hawk_head',len(v))*hw;FG.put('silk|hawk',v[m],i,uv,W[m],np.ones(3),n[m]);heap('hawk',o+[.0,0,.0],7,2,.030,(.10,.08));now(f'hawk {len(f)}')
if STAR==3:
    VV=[];FF=[];NN=[];WW=[];PX=lambda L:(np.array(L,float)-[1038,722])*[.0032,-.00318]
    for b,Q,sd,sg in (('wing_R',PX([(890,62),(925,100),(960,190),(975,300),(985,480),(1005,722),(925,722),(905,640),(850,590),(800,470),(760,420),(725,330),(658,232),(700,140),(750,130),(800,95)]),7,-1),('wing_L',PX([(1155,72),(1240,130),(1290,235),(1348,285),(1330,380),(1270,460),(1255,530),(1190,640),(1150,722),(1070,722),(1085,500),(1095,300),(1090,185),(1120,110)]),11,1)):
        sdf=broken(Q,-.34,.26,sd,.30,.060,lambda p:-.16*np.maximum(np.abs(p[:,0])-.2,0)+.30*np.maximum(np.abs(p[:,0])-.45,0)**2);v,f=carve(sdf,(Q[:,0].min()-.08,0.,-.80),(Q[:,0].max()+.08,Q[:,1].max()+.08,.10),.0135,8500);FF.append(f+sum(map(len,VV)));VV.append(v);NN.append(facing(sdf,v,.006));WW.append(pick(b,len(v)))
    V,F,N,W=np.vstack(VV),np.vstack(FF),np.vstack(NN),np.vstack(WW);m,i,uv=coat(FG,'slab',V,F,W,N,stonepaint(V,F,N,.40,(-1.1,.0),.0075),2048,896,768,rough=.72,cav=22,es=384,q=84);FG.put('silk|slab',V[m],i,uv,W[m],np.ones(3),N[m]);heap(('wing_R','wing_L'),v3(0,0,-.20),24,3,.075,(.50,.12));now(f'wings {len(F)}')
