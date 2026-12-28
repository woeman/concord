# ------------------------------------------------------------------ the storm that is his left half, and the tall ears. Run inside uga_more.py
o,g,f=held('R');bn='arm_R_03'      # a dagger made of lightning, longer than his arm both ways
for sd,rr,am in ((3,.0165,.060),(8,.0065,.095),(15,.005,.12)):
    bolt(zig(o-g*.03,o+g*.96,15,am,sd),rr,.0008,bn,sd,6,.20);bolt(zig(o+g*.03,o-g*.74,12,am,sd+1),rr*.95,.0008,bn,sd+1,5,.17)
vb,fb=boss(.030,90,1.);FG.put(SK,vb+o,fb,None,bn,G_(255,250,232))
# ears like towers
for S_,m in (('L',1),('R',-1)):
    e0=J['ear_'+S_]+[0,-.03,0];H_=.44;nv,nu=17,11;v=np.linspace(0,1,nv);u=np.linspace(-1,1,nu);wd=.066*np.interp(v,[0,.12,.35,.62,.85,1],[.80,.95,1.05,.86,.46,.03]);G=np.zeros((nv,nu,3))
    for i in range(nv):th=u*1.35*(1-.25*v[i]);G[i]=e0+np.stack([np.sin(th)*wd[i]*m,np.full(nu,H_*v[i]),-np.cos(th)*wd[i]*1.05+wd[i]*.6-.05*v[i]**2],-1)+np.array([m*(.030*v[i]+.02*np.sin(v[i]*3)),0,0])
    W=np.zeros((nv,nu,len(B)));W[...,IX('ear_'+S_)]=1;cen=e0+np.array([0,1.,0])*(H_*v)[:,None,None];vt=v[:,None,None];CT.sheet(G,W,MN,(SKIN*1.0*(1-.25*vt)+STEEL*.25*vt)*np.ones((nv,nu,1)),uv=2,out=(G-cen)*[1,0,1]-np.array([0,0,.03]),lining=G_(150,84,62)*.85,th=.013)
    rim=np.vstack([G[:,0],G[::-1,-1]]);SM.tube(rim,np.interp(np.linspace(0,1,34),[0,.45,.5,.55,1],[.011,.008,.006,.008,.011]),MN,'ear_'+S_,SKIN*1.08,6)
    for i in range(10):p=e0+[m*.012*(i%3-1)*2,.02+.011*i,-.010];hair(p,np.array([0,0,1.]),np.array([-m*.12,.8,.35]),.12+.04*rng.random(),.045,(0,0,0),-.05,.05,6,i,0.,1.1,FG.bone('ear_'+S_,1)[0])
now('ears')
# ---- the cloud: soft smoke, painted with its own light (no court shades it), whole beside him and torn to rags further out
SC=.60;ctr=np.array([.24,1.42,-.18]);sq=lambda P:np.c_[ctr+(np.atleast_2d(P)[:,:3]-ctr)*SC,np.atleast_2d(P)[:,3:]*SC*.92]
PUFF=sq(np.array([(.27,1.50,-.20,.17),(.36,1.72,-.30,.22),(.60,1.88,-.32,.26),(.80,2.10,-.34,.22),(.52,2.16,-.36,.20),(.90,1.66,-.24,.24),(.62,1.52,-.20,.24),(.78,1.30,-.18,.22),(.50,1.22,-.20,.20),(.56,1.00,-.18,.19),(.38,1.02,-.19,.15),(.44,.78,-.16,.15),(.40,.58,-.14,.11)]))
FAR=sq(np.array([(1.12,1.98,-.30,.16),(1.22,1.60,-.24,.15),(1.08,1.30,-.20,.15),(.84,1.02,-.18,.13),(.66,.76,-.16,.10),(1.02,2.30,-.34,.12),(1.42,1.78,-.26,.09),(1.34,1.38,-.2,.08)]))      # what has broken away
ON=np.array([(.25,1.45,-.01,.095),(.31,1.37,-.07,.10),(.35,1.28,-.03,.07)])      # what rides on his shoulder
def lumps(PU,small,n,seed):      # smaller billows budding from the big ones, and smaller again from those
    r=np.random.default_rng(seed);o=[*PU]
    for size,m in small:
        base=np.array(o)
        for _ in range(int(n*m)):x,y,z,R=base[r.integers(len(base))];d=n_(r.normal(size=3)*[1,1,.9]);k=R*r.uniform(*size);o.append((x+d[0]*R*.86,y+d[1]*R*.86,z+d[2]*R*.80,k))
    return np.array(o)
def cloud(PU,k,rag):
    T=cKDTree(PU[:,:3])
    def f(p):d,i=T.query(p,k=min(18,len(PU)),workers=-1);q=d-PU[i,3];m=q.min(1);return m-k*np.log(np.exp(-(q-m[:,None])/k).sum(1))-rag*(z3(p,7,3)+.5*z2(p,19,2))
    return f
BN=['storm_1','storm_2','storm_3','storm_4'];BC=ctr+(np.array([(.30,1.50,-.18),(.62,2.0,-.32),(.98,1.52,-.22),(.52,.78,-.16)])-ctr)*SC
def stormw(X):d=np.linalg.norm(X[:,None]-BC,axis=2);w=np.exp(-(d/.17)**2*1.3)+1e-9;w/=w.sum(1,keepdims=True);W=np.zeros((len(X),len(B)));W[:,[IX(b) for b in BN]]=w;return W
def smoke(n=512):      # drifting smoke for the mass of it, and four torn wisps for its edge: root at the bottom
    r=np.random.default_rng(9);g=lambda s,m=n,mode='wrap':(lambda a:a/a.std())(nd.gaussian_filter(r.normal(size=(m,m)),s,mode=mode));w=np.stack([g(34)*26,g(34)*26]);Y,X=np.mgrid[0:n,0:n].astype(float);wp=lambda a:nd.map_coordinates(a,[Y+w[0],X+w[1]],order=1,mode='wrap')
    t=wp(g(26))*.5+wp(g(11))*.38+wp(g(5))*.24;t=(t-t.min())/np.ptp(t);save((.62+.46*t)[...,None]*np.array([.97,.99,1.03]),tg+'cloud-c.png')
    h=n//2;out=np.zeros((n,n,4))
    for c in range(4):
        y,x=np.mgrid[0:h,0:h]/(h-1.);y=1-y;gg=lambda s:g(s,h,'reflect');D=np.full((h,h),9.);x=x+gg(16)*.012+gg(6)*.006;y=y+gg(16)*.012+gg(6)*.006;lit=np.zeros((h,h))
        for i in range(46):      # round puffs, large at the root, small and parted from each other at the tip
            t=(i+.5)/46;R=(.17*(1-t)**.75+.022)*r.uniform(.75,1.15);cx=.5+.13*np.sin(t*4.2+c*1.6)*t+r.normal()*.115*(1-.35*t);cy=.05+.83*t+r.normal()*.03;cx=np.clip(cx,R+.03,.97-R);cy=min(cy,.96-R);q=np.hypot(x-cx,(y-cy)*1.08)-R;up=q<D;D=np.where(up,q,D);lit=np.where(up,np.clip((y-cy)/R,-1,1)*np.clip(-q/R*1.5+.2,0,1),lit)
        a=-D*9+(gg(8)*.16+gg(4)*.11+gg(2)*.05)*(.35+.9*y);lit=nd.gaussian_filter(lit,3)
        k=(c//2*h,c%2*h);v=.83+.10*lit+.03*gg(12)+.02*gg(5);out[k[0]:k[0]+h,k[1]:k[1]+h]=np.dstack([v*.97,v*.99,v*1.03,smooth(a,-.06,.10)])
    save(np.clip(out,0,1),tg+'wisp-c.png')
smoke();FG.tex['cloud']=dict(c=tg+'cloud-c.png',rough=1,metal=0,unlit=1,size=384,q=84);FG.tex['wisp']=dict(c=tg+'wisp-c.png',rough=1,metal=0,unlit=1,mask=1,cut=.45,size=512,q=84);CD='hide|cloud';WS='hide|wisp'
DEEP,LOW,HIGH=G_(34,40,62),G_(70,81,114),G_(136,149,184);WARM=G_(255,196,116)
BOLT=[[(.92,1.98),(.76,1.84),(.80,1.64),(.60,1.50),(.62,1.34)],[(.42,1.20),(.56,1.04),(.46,.86)],[(1.02,1.98),(.86,1.82),(.82,1.64),(.62,1.52),(.44,1.44)],[(.92,1.44),(1.06,1.34),(1.22,1.24)],[(.44,1.12),(.58,.98),(.58,.80)]];BOLT=[[tuple(ctr[:2]+(np.array(p)-ctr[:2])*SC) for p in b] for b in BOLT]
LIT=cKDTree(np.array([np.array(b[i])*(1-t)+np.array(b[i+1])*t for b in BOLT for i in range(len(b)-1) for t in np.linspace(0,1,8)]))
def paintc(X,N,up=0.):      # light from above, deep blue in the folds, warm where lightning runs
    t=np.clip(.42+.34*N[:,1]+.06*N[:,2]+.20*z1(X,4,2)+up,0,1)[:,None];c=np.where(t<.5,DEEP+(LOW-DEEP)*t*2,LOW+(HIGH-LOW)*(t*2-1));g=np.exp(-(LIT.query(X[:,:2])[0]/.034)**2)[:,None]*.34;return c*(1-g)+WARM*g
def heap(PU,k,rag,faces,W,lo,hi,step=.012):
    fn=cloud(PU,k,rag);cv,cf=clay.carve(fn,lo,hi,step,faces,coarse=4,keep='all');N=normals(cv,cf);A_,dg=clay.rings(cv,cf);mean=clay.eased(cv,cf,10,.6,(A_,dg));o_=np.clip(((cv-mean)*N).sum(1)/.012,-1,1);S=clay.facing(cloud(PU,k*2.2,0),cv,.03);a=np.abs(N).argmax(1);U=np.stack([np.where(a==0,cv[:,2],cv[:,0]),np.where(a==1,cv[:,2],cv[:,1])],1)*1.7;FG.put(CD,cv,cf,U,W(cv) if callable(W) else FG.bone(W,len(cv)),paintc(cv,S,.24*o_),N);return cv,cf,S
P1=lumps(PUFF,(((.34,.80),4.0),((.20,.50),10.)),18,5);P1=P1[(P1[:,0]-P1[:,3]*.8>.10)|(P1[:,1]<1.42)]
cv,cf,CS=heap(P1,.030,.012,10500,stormw,(-.3,.35,-.80),(1.20,2.35,.25));fv_,ff_,FS=heap(lumps(FAR,(((.4,.8),3),),8,8),.022,.022,2600,stormw,(.3,.4,-.7),(1.5,2.5,.3));ov,of_,OS=heap(lumps(ON,(((.45,.7),4),),6,6),.018,.010,1100,'arm_L_01',(.0,1.05,-.30),(.60,1.75,.22),.010);ct=bvh(np.vstack([cv,fv_]),np.vstack([cf,ff_+len(cv)]))
def rags(X,S,n,size,W,seed,out=1.):      # torn wisps standing out from it on every side, so that no edge of it is a hard round one
    r=np.random.default_rng(seed)
    for i in range(n):
        k=int(r.integers(len(X)));p,m=X[k],S[k]
        if m[0]<-.35 and p[0]<.30 or abs(m[2])>.72:continue
        d=n_(m*[1,1,.55]+np.array([.38*out,.16,0])+r.normal(size=3)*.18);v=n_(np.cross(d,[0,0,1.]) if i%3 else np.cross(d,[0,1.,.1]));h=r.uniform(*size);w=h*r.uniform(.75,1.05);t=np.linspace(0,1,4);nn=np.cross(v,d);C_=p-d*h*.42+d*(h*t)[:,None]+nn*(h*.16*np.sin(t*2.2+i))[:,None]+np.array([.10,.07,0])*(h*t**2)[:,None];G=C_[:,None]+v*(np.array([-.5,.5])*w)[None,:,None];c=int(r.integers(4));q0,q1=(c%2)*.5,(c//2)*.5;U=np.stack([np.broadcast_to(q0+np.array([.005,.495])[::r.choice([-1,1])],(4,2)),np.broadcast_to(q1+.495-.49*t[:,None],(4,2))],-1);Xs=G.reshape(-1,3);FG.put(WS,Xs,grid(4,2),U.reshape(-1,2),W(np.repeat(p[None],8,0)) if callable(W) else W,paintc(np.repeat(p[None],8,0)+(Xs-p)*.4,np.repeat(m[None],8,0),.02+.04*r.random()),np.repeat(m[None],8,0))
rags(cv,CS,170,(.17,.27),stormw,1);rags(fv_,FS,130,(.14,.24),stormw,2,1.4);rags(ov,OS,16,(.09,.14),'arm_L_01',3);hx=np.array([(.21+.05*np.sin(i*2.1),1.12-.030*i,.03+.05*np.cos(i*1.7)) for i in range(20)]);rags(hx,n_(hx*[1,0,.6]+np.array([.1,-.02,0])),14,(.12,.18),'storm_4',4);now('cloud')
# lightning crawling over the face of it
def crawl(L_,r0,seed,forks=4,m=1):      # m: -1 for the back of it, which players mostly see
    Q=np.concatenate([zig(np.array([*L_[i],0.]),np.array([*L_[i+1],0.]),7,.13,seed+i)[:-1 if i<len(L_)-2 else None] for i in range(len(L_)-1)]);O=[]
    for x,y,_ in Q:
        h=ct.ray_cast((x,y,1.5*m),(0,0,-1.*m),3.);O.append([x,y,(h[0][2]+(.020 if m>0 else -.030) if h[0] is not None else (O[-1][2] if O else -.05*m))])
    O=np.array(O);O[:,2]=nd.gaussian_filter1d(O[:,2],1.);w=stormw(O.mean(0)[None])[0];bolt(O,r0,.0008,w,seed,forks,.20)
for b,r0,sd,fk,m in zip(BOLT,(.0085,.0065,.0085,.0065,.006),(61,71,11,21,41),(6,4,6,4,4),(-1,-1,1,1,1)):crawl(b,r0,sd,fk,m)
for sg,L_ in ((1,[(.02,1.30),(.05,1.24),(.015,1.17),(.05,1.09)]),):      # and splitting his breast where the two halves meet
    Q=[]
    for x,y in np.concatenate([zig(np.array([*L_[i],0.]),np.array([*L_[i+1],0.]),4,.16,51+i)[:-1,:2] for i in range(len(L_)-1)]):h=body.tree().ray_cast((x,y,1.),(0,0,-1.),2.);Q.append(np.array(h[0])+[0,0,.002])
    bolt(np.array(Q),.0045,.0008,'spine_03',61,2,.07)
# the claws of the hand that is already storm
for fg in range(1,6):
    a,b=P.jn(f'l-finger-{fg}-3'),P.jn(f'l-finger-{fg}-4');d=n_(b-a);pl=n_(M0.hand['L']['p']);t=np.linspace(0,1,8);L_=.085;C_=b-d*.018+d*(L_*np.sin(t*1.2))[:,None]+pl*(.042*t**2)[:,None];bnm=('thumb','index','fist','fist','fist')[fg-1];X,F,U,N=tube(C_,.0165*(1-t)**.7+.0005,7);FG.put('hide|claw',X,F,U,f'{bnm}_L_3',G_(26,28,38)*(1+1.2*U[:,1:2]),N)
