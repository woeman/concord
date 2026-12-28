# What Og carries: at one star a boulder, at three a whole mountain with its forest (run by og.py)
O=J['load']
hol=lambda p:ell(p,P.hd([0,.80,.05]),(.155,.21,.19) if STAR==1 else (.180,.24,.23))      # room for his head
if STAR==1:
    eg=boulder((.53,.42,.44),20,11,.012,least=.66);sdf=lambda p:cut(eg(p-O),hol(p),.03);v,f=carve(sdf,O-[.62,.45,.52],O+[.62,.45,.52],.0125,9000);n=facing(sdf,v,.006);m,i,uv=coat(FG,'rock',v,f,None,n,rockpaint(v,f,n,G_(112,100,84),G_(84,76,54),.34,2,.022),2048,768,768,rough=.9,cav=20);FG.put('silk|rock',v[m],i,uv,'load',np.ones(3),n[m]);now(f'boulder {len(f)}')
if STAR==3:
    nA,nB=Noise(61),Noise(62);PK=((0,.03,.66,.34,0),(-.30,-.02,.34,.22,1),(.31,.0,.33,.22,2),(.17,.16,.20,.15,3),(-.13,.17,.17,.14,4),(.10,-.20,.40,.24,5),(-.18,-.18,.36,.22,6))
    def high(x,z):      # how high the ground stands: ridges running down from a few sharp peaks
        h=.012+.012*nA(np.c_[x,z,0*x],5.,2)
        for a,b,H,w,k in PK:d=np.hypot(x-a,(z-b)*1.1);t=np.arctan2(z-b,x-a);rg=1+.20*np.cos(t*5+k*1.7+3*d)+.10*np.cos(t*11+k);h=np.maximum(h,H*(1-d/(w*rg))**1.0+.022*nB(np.c_[x,z,0*x],9.,3))
        return h
    rim=lambda t:1+.055*np.sin(t*3+1)+.05*np.sin(t*7+2)+.03*np.sin(t*13)
    def mount(p):
        q=p-O;x,y,z=q.T;t=np.arctan2(z,x);r_=np.hypot(x/.60,z/.46)/rim(t);col=.030*np.abs(np.sin(t*17+2*nA(q,3.)))+.030*nB(np.c_[q[:,0],q[:,1]*.35,q[:,2]],7.,3);k=np.clip((y+.40)/.40,0,1);side=(r_-(.24+.76*k**.55))*.42-col*(y<-.01);st=.018*np.floor(3*nA(q+4,2.5,2))/3;up=(y-high(x,z))*.62;return cut(np.maximum(np.maximum(up,side-st*(y<-.03)),-(y+.40)),hol(p),.03)*.85
    v,f=carve(mount,O-[.72,.42,.58],O+[.72,.78,.58],.0105,17000);n=facing(mount,v,.006);RK=rockpaint(v,f,n,G_(118,107,95),G_(84,80,54),.30,3,.010)
    def scene(p,nr):
        C,h,_=RK(p,nr);q=p-O;x,y,z=q.T;a,b=nA(q,8.,3),nB(q,26.,2);sn=smooth(y+.10*nr[:,1]+.030*a,.27,.36)*smooth(nr[:,1]+.25*b,.10,.42);sn=np.maximum(sn,smooth(y,.50,.60)*.85);C=C*(1-sn[:,None])+G_(238,240,246)*sn[:,None]*(1+.03*b)[:,None];h=h*(1-.7*sn)+.004*sn
        gr=smooth(nr[:,1]+.18*a,.45,.78)*smooth(.16-y+.03*a,0,.05)*smooth(y,-.05,-.01);G=G_(74,92,40)*(1+.20*a+.16*b)[:,None];C=C*(1-gr[:,None])+G*gr[:,None];C=C*(1-.35*smooth(-y,.0,.4)*(1-gr))[:,None];return np.clip(C,0,1),h,None
    m,i,uv=coat(FG,'mount',v,f,None,n,scene,2048,1024,1024,rough=.88,cav=20);FG.put('silk|mount',v[m],i,uv,'load',np.ones(3),n[m]);now(f'mountain {len(f)}')
    r=np.random.default_rng(5);T=[];tr=bvh(v,f)
    while len(T)<120:
        x,z=r.uniform(-.58,.58),r.uniform(-.44,.44)
        if np.hypot(x/.60,z/.46)>.93*rim(np.arctan2(z,x)) or nA(np.array([[x,z,3.]]),4.)[0]<-.35 or any(np.hypot(x-a,z-b)<.030 for a,b in T):continue
        h=tr.ray_cast(tuple(O+[x,.9,z]),(0,-1,0),1.5)
        if h[0] is None or h[0][1]-O[1]>.17 or h[1][1]<.45:T.append((9,9)) if r.random()<.002 else None;continue
        T.append((x,z));p=np.array(h[0]);H=r.uniform(.055,.105)*(1.15 if z<.1 else .9);tn=G_(52,70,34)*r.uniform(.7,1.25)*np.array([r.uniform(.85,1.2),1,1]);SM.lathe([(-.01,H*.05),(H*.22,H*.05)],p,[0,1,0],'silk|grain','load',G_(84,60,40),4)
        for lo_,hi_,w in ((.18,.62,.26),(.42,.84,.20),(.64,1.05,.135)):SM.lathe([(H*lo_,H*w),(H*(lo_+.02),H*w*.98),(H*hi_,.0005)],p,[r.normal()*.03,1,r.normal()*.03],'silk|grain','load',tn*(.75+.5*lo_),6)
    now('forest')
