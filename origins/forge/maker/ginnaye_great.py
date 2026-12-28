# The one great shield, and the sun behind their heads (run by ginnaye.py at three stars)
SG=Smith(OUT,CB,1.3);O=CJ['shield'];Ht,Wt,Wb,RAD=1.40,.43,.27,.90      # height, half width at the top and at the foot, how far round it bends
def edge(v):return Wb+(Wt-Wb)*smooth(v,-.05,.92)**.85-.035*np.maximum(0,v-.90)/.10      # half width, foot (0) to top (1)
def face(u,v,d=0.):      # a place on the front of it: u from -1 to 1 across, v from 0 to 1 up
    u,v,d=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float),np.asarray(d,float));w=edge(v)*u;a=w/RAD;b=.050*np.sin(np.pi*np.clip(v,0,1));top=.045*(1-u**2)*smooth(v,.8,1.)-.030*(1-u**2)*smooth(1-v,.85,1.);return np.stack([O[0]+np.sin(a)*(RAD+d),O[1]-Ht/2+Ht*v+top,O[2]+np.cos(a)*(RAD+d)-RAD+b],-1)
def picture_():      # beaten red bronze: old blows across it, rust in the hollows, the high places rubbed bright
    h,w=1024,576;r=np.random.default_rng(21);g=lambda s_:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(h,w)),s_));y,x=np.mgrid[:h,:w];pt=np.c_[r.random(520)*w,r.random(520)*h];d=cKDTree(pt).query(np.stack([x+g(14)*6,y+g(14)*6],-1).reshape(-1,2))[0].reshape(h,w)/22;ham=-np.minimum(d,1.2)**2;H=.55*ham+.9*g(40)+.35*g(12);cut=np.zeros((h,w));lip=np.zeros((h,w))
    for a,cx,cy,L,k in ((-.75,.30,.17,250,1.),(-.62,.62,.12,170,.7),(-.95,.70,.60,300,1.),(-.70,.28,.62,230,.9),(-.55,.50,.80,260,1.),(-1.05,.20,.42,150,.7),(.5,.78,.30,120,.6),(-.8,.55,.92,150,.7),(-.68,.82,.78,140,.6),(-.5,.18,.86,130,.6)):
        dx,dy=x-cx*w,y-cy*h;s=dx*np.cos(a)+dy*np.sin(a);t=-dx*np.sin(a)+dy*np.cos(a)+5*g(18)*.6;m=smooth(L/2-np.abs(s),0,L*.35);wd=2.0+3.2*m*k;cut=np.maximum(cut,np.exp(-(t/wd)**2)*m*k);lip=np.maximum(lip,np.exp(-((t-wd*2.1)/3.)**2)*m*k)
    for _ in range(150):a=r.uniform(-1.4,.2);cx,cy=r.random()*w,r.random()*h;L=r.uniform(20,90);dx,dy=x-cx,y-cy;s=dx*np.cos(a)+dy*np.sin(a);t=-dx*np.sin(a)+dy*np.cos(a);cut=np.maximum(cut,.45*np.exp(-(t/1.1)**2)*smooth(L/2-np.abs(s),0,8)*r.uniform(.3,1))
    rust=smooth(g(44)+.7*g(15)+.3*g(4),-.3,1.3);C=np.array([.88,.55,.31])*(1+.10*g(28)+.05*g(5)+.13*ham)[...,None];C=C*(1-rust[...,None]*.75)+np.array([.50,.21,.11])*(1+.12*g(7))[...,None]*rust[...,None]*.75;C=C*(1-.35*smooth(g(10),1.1,2.3)[...,None]);u=x/w*2-1;v=y/h;ed=np.maximum(np.abs(u),np.abs(v*2-1));C=C*(1-.35*smooth(ed,.72,.95))[...,None]
    C=C*(1-.62*cut)[...,None]+np.array([.95,.66,.42])*(lip*.5)[...,None];hh=3.4*H-9*cut+3*lip-.8*rust*g(3);gx,gy=np.gradient(hh,axis=1)*.42,np.gradient(hh,axis=0)*.42;z=1/np.sqrt(1+gx**2+gy**2);save(np.clip(C,0,1),TAG+'-great-c.png');save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),TAG+'-great-n.png');FG.tex['great']=dict(c=TAG+'-great-c.png',n=TAG+'-great-n.png',rough=.44,metal=.55,size=896,bumps=896)
picture_();nu,nv=23,34;u,v=np.meshgrid(np.linspace(-1,1,nu),np.linspace(0,1,nv));back=np.array([O[0],O[1],O[2]-1.5]);rib=.012*np.exp(-((np.abs(u)-.86)/.035)**2);X=face(u,v,rib);sheet('metal|great',X,np.stack([u*.5+.5,1-v],-1),OUT.bone('shield',nu*nv),np.ones(3)*(1-.20*np.exp(-((np.abs(u)-.79)/.05)**2))[...,None],np.tile(back,(nu*nv,1)),False,OUT);Xb=face(u,v,-.035);sheet('silk|grain',Xb,np.stack([u*1.2,v*2.4],-1),OUT.bone('shield',nu*nv),WOOD*(.62+.2*(np.floor(u*4)%2))[...,None],np.tile(back+[0,0,4.],(nu*nv,1)),False,OUT)
rnd=np.r_[np.c_[np.linspace(-1,1,16),np.zeros(16)],np.c_[np.ones(26),np.linspace(0,1,26)][1:],np.c_[np.linspace(1,-1,16),np.ones(16)][1:],np.c_[-np.ones(26),np.linspace(1,0,26)][1:]];Lp=face(rnd[:,0],rnd[:,1],-.012);W_s=OUT.bone('shield',len(Lp));RD=G_(218,146,90)
SG.bead(Lp,.0230,'metal|beaten',RD,W_s,10,True,step=.03);inn=face(rnd[:,0]*.915,.035+rnd[:,1]*.930,.006);SG.bead(inn,.0100,'metal|beaten',RD*.85,W_s,7,True,step=.03)
def stud(p,no,r_,tone):
    q,f=boss(r_,18,.75);a=n_(np.cross([0,1,0],no));b=np.cross(no,a);OUT.put('metal|beaten',p+q[:,0:1]*a+q[:,1:2]*b+q[:,2:]*no,f,q[:,:2]*5,'shield',tone)
k=tidy(Lp)
for s_ in (np.arange(34)+.5)/34*k[-1]:
    u_=np.interp(s_,k,rnd[:,0])*.955;v_=.018+np.interp(s_,k,rnd[:,1])*.964;p=face(u_,v_,.012);no=n_(np.cross(face(u_+.01,v_)-face(u_-.01,v_),face(u_,v_+.01)-face(u_,v_-.01)));no=no*np.sign(no[2]);stud(p,no,.0150,RD*1.25)
c=face(0.,.655,0.);SG.lathe([(-.03,.190),(.012,.190),(.022,.182),(.022,.170),(.010,.160),(.010,.146),(.024,.138),(.030,.128),(.022,.116),(.030,.106),(.066,.096),(.100,.074),(.122,.044),(.130,.020),(.150,.0)],c-v3(0,0,.012),(0,0,1),'metal|beaten','shield',RD*1.12,36,(3,4),front=v3(0,1,0))
for a in np.arange(12)/12*TW:stud(c+v3(np.cos(a)*.153,np.sin(a)*.153,.004),v3(0,0,1.),.0105,RD*1.3)
# the sun: long thin blades of light, standing in a fan behind them all
FG.tex['ray']=dict(rough=1.,metal=0,unlit=1);RC=CJ['rays'];r=np.random.default_rng(3);n=31
for i in range(n):
    a=(i+.5)/n*2-1;t=a*np.pi*.62+r.normal()*.012;long_=(1.12 if i%2==0 else .72)*(1.0-.14*abs(a))*r.uniform(.92,1.10);w=.017 if i%2==0 else .0095;d=v3(np.sin(t),np.cos(t),0);s=v3(np.cos(t),-np.sin(t),0);q=np.array([.30,.42,.60,.8,1.]);wd=w*np.array([.35,1.,.85,.5,.02]);L_=np.array([RC+d*long_*k_*1. for k_ in q])*1.;X=np.stack([L_-s*wd[:,None],L_+v3(0,0,.006),L_+s*wd[:,None]],1);tone=np.array([[1.,.80,.40],[1.,.72,.28],[.95,.58,.18],[.78,.44,.13],[.55,.28,.08]])*(1. if i%2==0 else .8)
    sheet('silk|ray',X,np.zeros((5,3,2)),OUT.bone('rays',15),np.repeat(tone[:,None],3,1),X.reshape(-1,3)-v3(0,0,1.),False,OUT);sheet('silk|ray',X[:,::-1],np.zeros((5,3,2)),OUT.bone('rays',15),np.repeat(tone[:,None],3,1)*.8,X[:,::-1].reshape(-1,3)+v3(0,0,1.),False,OUT)
now('the great shield')
