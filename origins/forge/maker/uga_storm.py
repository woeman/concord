# ------------------------------------------------------------------ the storm that is his left half, and the tall ears. Run inside uga_more.py
o,g,f=held('R');bn='arm_R_03'      # a dagger made of lightning, longer than his arm both ways
for sd,rr,am in ((3,.040,.045),(8,.012,.11)):
    bolt(zig(o-g*.05,o+g*.92,8,am,sd)*1.,rr,.002,bn,sd,5,.22);bolt(zig(o+g*.05,o-g*.70,7,am,sd+1),rr*.9,.002,bn,sd+1,4,.18)
vb,fb=boss(.052,160,1.);FG.put(SK,vb+o,fb,None,bn,SPARK)
# ears like towers
for S_,m in (('L',1),('R',-1)):
    e0=J['ear_'+S_]+[0,-.03,0];H_=.44;nv,nu=17,11;v=np.linspace(0,1,nv);u=np.linspace(-1,1,nu);wd=.066*np.interp(v,[0,.12,.35,.62,.85,1],[.80,.95,1.05,.86,.46,.03]);G=np.zeros((nv,nu,3))
    for i in range(nv):th=u*1.35*(1-.25*v[i]);G[i]=e0+np.stack([np.sin(th)*wd[i]*m,np.full(nu,H_*v[i]),-np.cos(th)*wd[i]*1.05+wd[i]*.6-.05*v[i]**2],-1)+np.array([m*(.030*v[i]+.02*np.sin(v[i]*3)),0,0])
    W=np.zeros((nv,nu,len(B)));W[...,IX('ear_'+S_)]=1;cen=e0+np.array([0,1.,0])*(H_*v)[:,None,None];vt=v[:,None,None];CT.sheet(G,W,MN,(SKIN*1.0*(1-.25*vt)+STEEL*.25*vt)*np.ones((nv,nu,1)),uv=2,out=(G-cen)*[1,0,1]-np.array([0,0,.03]),lining=G_(150,84,62)*.85,th=.013)
    rim=np.vstack([G[:,0],G[::-1,-1]]);SM.tube(rim,np.interp(np.linspace(0,1,34),[0,.45,.5,.55,1],[.011,.008,.006,.008,.011]),MN,'ear_'+S_,SKIN*1.08,6)
    for i in range(9):p=e0+[m*.012*(i%3-1)*2,.03+.012*i,-.015];lock(p,np.array([0,0,1.]),np.array([-m*.1,.8,.6]),.11+.04*rng.random(),.026,FG.bone('ear_'+S_,1)[0],Z,.3,-.1,.05,6,5,1.15)
now('ears')
# ---- the cloud: heaps of round billows run together, creased between
PUFF=np.array([(.27,1.50,-.20,.17),(.36,1.70,-.30,.22),(.60,1.86,-.32,.27),(.86,2.08,-.34,.25),(.54,2.16,-.36,.22),(1.10,1.92,-.30,.21),(.90,1.66,-.24,.27),(1.20,1.58,-.24,.18),(.62,1.52,-.20,.24),(.78,1.30,-.18,.24),(1.04,1.32,-.20,.17),(.50,1.22,-.20,.19),(.56,1.00,-.18,.19),(.80,1.04,-.18,.16),(.38,1.02,-.19,.14),(.44,.80,-.16,.16),(.64,.80,-.16,.13),(.42,.60,-.14,.13),(.56,.60,-.14,.09),(.36,.45,-.11,.09),(.40,2.02,-.40,.17)])
PUFF2=np.array([(.27,1.44,.02,.125),(.31,1.36,-.06,.12),(.37,1.29,.0,.095),(.21,1.53,-.02,.10)])      # what rides on his shoulder
def lumps(PU,small,n,seed):      # smaller billows budding from the big ones, and smaller again from those
    r=np.random.default_rng(seed);o=[*PU]
    for size,m in small:
        base=np.array(o);
        for _ in range(int(n*m)):
            x,y,z,R=base[r.integers(len(base))];d=n_(r.normal(size=3)*[1,1,.9]);k=R*r.uniform(*size);o.append((x+d[0]*R*.86,y+d[1]*R*.86,z+d[2]*R*.80,k))
    return np.array(o)
def cloud(PU,k):
    T=cKDTree(PU[:,:3])
    def f(p):
        d,i=T.query(p,k=min(22,len(PU)),workers=-1);q=d-PU[i,3];m=q.min(1);return m-k*np.log(np.exp(-(q-m[:,None])/k).sum(1))-.004*z3(p,14)
    return f
bil=None
BN=['storm_1','storm_2','storm_3','storm_4'];BC=np.array([(.30,1.50,-.18),(.62,2.0,-.32),(.98,1.52,-.22),(.52,.78,-.16)])
def stormw(X):d=np.linalg.norm(X[:,None]-BC,axis=2);w=np.exp(-(d/.26)**2*1.3)+1e-9;w/=w.sum(1,keepdims=True);W=np.zeros((len(X),len(B)));W[:,[IX(b) for b in BN]]=w;return W
def puffs(r,g):s=g(20);t=g(6);return np.clip(.84+.07*s+.06*t+.02*g(2),.3,1.1)[...,None]*np.array([.98,1,1.03]),t*6+g(3)*.8
clay.tile(tg+'cloud',FG.tex,puffs,size=512,rough=.95,bump=.22);FG.tex['cloud']=FG.tex.pop(tg+'cloud');CD='hide|cloud'
LOW,HIGH=G_(34,38,54),G_(158,165,192)
def heap(PU,k,faces,W,lo,hi):
    fn=cloud(PU,k);cv,cf=clay.carve(fn,lo,hi,.013,faces,coarse=4);N=normals(cv,cf);A_,dg=clay.rings(cv,cf);mean=clay.eased(cv,cf,10,.6,(A_,dg));out_=np.clip(((cv-mean)*N).sum(1)/.012,-1,1);t=np.clip(.32+.44*out_+.34*N[:,1]+.10*z1(cv,3)-.22*smooth(cv[:,0],.5,1.2),0,1)[:,None];a=np.abs(N).argmax(1);U=np.stack([np.where(a==0,cv[:,2],cv[:,0]),np.where(a==1,cv[:,2],cv[:,1])],1)*1.5;FG.put(CD,cv,cf,U,W(cv) if callable(W) else W,LOW*(1-t)+HIGH*t,N);return cv,cf
P1=lumps(PUFF*[.90,.98,1,.86],(((.34,.80),4.0),((.20,.50),14.)),26,5);P2=lumps(PUFF2*[1,1,1,.86],(((.40,.62),4),((.4,.6),6)),8,6);P3=lumps(np.array([(.25,1.06,.05,.085),(.29,.93,.06,.080),(.30,.80,.02,.085),(.29,.68,-.02,.070),(.26,1.17,-.03,.08)]),(((.6,.8),5),),6,7)
P1=P1[(P1[:,0]-P1[:,3]*.8>.10)|(P1[:,1]<1.45)]      # his mane stays clear of it from behind
cv,cf=heap(P1,.033,17000,stormw,(-.75,.20,-.90),(1.60,2.65,.35));heap(P2,.012,2400,'arm_L_01',(.0,1.05,-.30),(.60,1.75,.28));heap(P3,.016,1500,'storm_4',(.05,.6,-.2),(.5,1.3,.3));ct=bvh(cv,cf);CN=normals(cv,cf);now('cloud')
# ragged ends of it, curling away
for i in range(40):
    k=int(rng.integers(len(cv)));p,n=cv[k],CN[k]
    if n[0]<-.2 and p[0]>0 or abs(n[2])>.80:continue
    s=rng.choice([-1,1]);t=np.linspace(0,1,12);L_=rng.uniform(.18,.34);d=n_(n*[1,1,.3]+np.array([.7,.15,0]));e=n_(np.cross(d,[0,0,1.]))*s;a=t**1.5*4.2;C_=p-n*.03+np.cumsum(np.stack([np.cos(a),np.sin(a)],1)@np.stack([d,e])*(L_/11*(1-.45*t))[:,None],0);X,F,U,N=tube(C_,rng.uniform(.024,.038)*np.interp(t,[0,.2,.6,1],[1.2,1.,.7,.04]),7,lambda q,b:.12*np.sin(b*2+q*8));FG.put(CD,X,F,U*[.4,.8],stormw(X),(LOW*.35+HIGH*.65)*(.62+.5*U[:,1:2]),N)
# lightning crawling over the face of it
def crawl(L_,r0,seed,forks=4,m=1):      # m: -1 for the back of it, which players mostly see
    Q=np.concatenate([zig(np.array([*L_[i],0.]),np.array([*L_[i+1],0.]),5,.16,seed+i)[:-1 if i<len(L_)-2 else None] for i in range(len(L_)-1)]);O=[]
    for x,y,_ in Q:
        h=ct.ray_cast((x,y,1.5*m),(0,0,-1.*m),3.);O.append([x,y,(h[0][2]+(.016 if m>0 else -.032) if h[0] is not None else (O[-1][2] if O else -.05*m))])
    O=np.array(O);O[:,2]=nd.gaussian_filter1d(O[:,2],1.);w=stormw(O.mean(0)[None])[0];bolt(O,r0,.003,w,seed,forks,.20)
crawl([(.92,1.98),(.74,1.84),(.80,1.64),(.56,1.50),(.60,1.34)],.015,61,5,-1);crawl([(.42,1.20),(.56,1.04),(.46,.86)],.011,71,3,-1);crawl([(1.04,1.96),(.86,1.82),(.82,1.64),(.62,1.52),(.44,1.44)],.014,11,5);crawl([(.98,1.44),(1.10,1.34),(1.24,1.22)],.011,21,4);crawl([(.58,1.96),(.74,2.14),(.92,2.12)],.009,31,3);crawl([(.44,1.12),(.58,.98),(.60,.78)],.010,41,3)
for sg,L_ in ((1,[(.02,1.36),(.05,1.26),(.015,1.17),(.05,1.09)]),(1,[(.06,1.33),(.14,1.38),(.20,1.33)])):      # and splitting his breast where the two halves meet
    Q=[]
    for x,y in np.concatenate([zig(np.array([*L_[i],0.]),np.array([*L_[i+1],0.]),4,.16,51+i)[:-1,:2] for i in range(len(L_)-1)]):h=body.tree().ray_cast((x,y,1.),(0,0,-1.),2.);Q.append(np.array(h[0])+[0,0,.002])
    bolt(np.array(Q),.0065,.0015,'spine_03',61,2,.07)
# the claws of the hand that is already storm
for fg in range(1,6):
    a,b=P.jn(f'l-finger-{fg}-3'),P.jn(f'l-finger-{fg}-4');d=n_(b-a);pl=n_(M0.hand['L']['p']);t=np.linspace(0,1,8);L_=.085;C_=b-d*.018+d*(L_*np.sin(t*1.2))[:,None]+pl*(.042*t**2)[:,None];bnm=('thumb','index','fist','fist','fist')[fg-1];X,F,U,N=tube(C_,.0165*(1-t)**.7+.0005,7);FG.put('hide|claw',X,F,U,f'{bnm}_L_3',G_(26,28,38)*(1+1.2*U[:,1:2]),N)
