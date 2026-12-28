# The Sea-horse of Byblos: python seahorse.py STAR   (KEEP=1 keeps the carved solids, QUICK=1 leaves out the soft shading)
import bpy,sys,os,time,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from horse import *;from horse import _o
from gear import *
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True);rng=np.random.default_rng(70+STAR)
WING={1:[(.17,1.09,.02),(.33,1.35,-.08),(.38,1.44,-.24)],2:[(.18,1.10,.03),(.45,1.50,-.06),(.62,1.71,-.22)],3:[(.18,1.12,.03),(.62,1.46,-.04),(1.00,1.93,-.12)]}[STAR]
P=Horse(WING);J=P.J
MANE=[(24,'neck_2'),(66,'neck_1'),(92,'chest')]      # three hanks of mane, each a chain of two
for i,(k,up) in enumerate(MANE):c=LINE[k]-DN[k]*GI[k];b=n_(np.array([0,.10,-1.]));P.add(f'mane_{i+1}_1',up,c);P.add(f'mane_{i+1}_2',f'mane_{i+1}_1',c+b*.20)
FG=Figure(f's{STAR}',P.B,J);SM=Smith(FG,P.B,1.4);stuffs(FG.tex,seed=5,tarnish={1:1,2:.55,3:.40}[STAR],tag=FG.tag+'-');tg=FG.tag+'-'
for k in ('metal','hair'):FG.tex[k].update(size=384,bumps=384)
N1,N2,N3=Noise(3),Noise(11),Noise(23);BRONZE=G_(176,120,58);GOLD=G_(206,142,60);PURPLE=G_(92,48,104)
one=lambda b,v:FG.bone(b,len(v))
# ------------------------------------------------------------------ solids
_c='/tmp/horse-solids.pkl'
if os.environ.get('KEEP') and os.path.exists(_c):S_=pickle.load(open(_c,'rb'))
else:
    S_=dict(body=mesh(body,(-.44,-.02,-.62),(.44,1.70,.66),.0075,15000),head=mesh(head,(-.19,.90,.34),(.19,1.85,1.24),.0055,9000),jaw=mesh(jaw,(-.14,.85,.42),(.14,1.55,1.18),.0055,1800),ear=mesh(ear,(-.02,1.5,.30),(.24,2.0,.80),.0030,700))
    pickle.dump(S_,open(_c,'wb'))
now('carved')
JOIN=at(-.27);bv,bf=S_['body'];bi=along(bv)[2];bf=bf[(bi[bf].min(1)<JOIN+9)|(bv[bf][:,:,2].mean(1)>.10)];u_=np.unique(bf);k_=np.zeros(len(bv),int);k_[u_]=range(len(u_));bv,bf=bv[u_],k_[bf];bw=P.follow(bv,bf)
# ------------------------------------------------------------------ his colours
HIDE={1:G_(112,101,87),2:G_(122,115,106),3:G_(88,63,46)}[STAR]
def fish(i,I,back):      # a scale's colour: where on the line, its own number, how near his back
    t=np.clip((np.asarray(i,float)-110)/130,0,1)[...,None];I=np.asarray(I)[...,None];b=np.asarray(back)[...,None]
    if STAR==1:c=G_(118,114,94)*(1-t)+G_(92,100,72)*t;c=c*(1-.30*b)*(.80+.36*I)
    elif STAR==2:e=smooth(t,.72,1.);c=G_(150,146,141)*(1-e)+G_(98,56,110)*e;c=c*(1-.16*b)*(.72+.46*I)
    else:
        e=smooth(t,.05,.75);c=G_(134,108,88)*(1-e)+G_(98,48,80)*e;c=c*(.68+.50*I);q=np.modf(I*7.31)[0];c=np.where((q>.80)&(t>.10),c*.35+G_(204,150,84)*.65,c);c=np.where((q<.13)&(t>.12),c*.35+G_(74,112,130)*.65,c)
    return np.clip(c,0,1)
def scaled(p,i):      # how far skin has given way to scales
    y,z,x=p[:,1],p[:,2],np.abs(p[:,0]);w=.05*N1(p,5)
    if STAR==2:return smooth(-z+w,-.40,-.24)*smooth(y+w,.66,.80)*(1-smooth(y+w*.6,1.22,1.42))*(1-.75*np.exp(-((x-.16)/.09)**2-((y-.80)/.13)**2)*(z>.2))
    return smooth(-z+w*1.4,{1:-.02,3:-.08}[STAR],{1:.16,3:.12}[STAR])*smooth(y+w,.60,.70)
def paint(parts,name,n,size,bumps,kind):
    V=np.vstack([v for v,f,w in parts]);o=np.r_[0,np.cumsum([len(v) for v,f,w in parts])];F=np.vstack([f+k for (v,f,w),k in zip(parts,o)]);W=np.vstack([w for v,f,w in parts]);N=normals(V,F);bend=np.zeros(len(V))
    import scipy.sparse as sp
    E=np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);A=sp.coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),shape=(len(V),)*2).tocsr();A=((A+A.T)>0).astype(float);d=np.asarray(A.sum(1)).ravel()[:,None]+1e-9;L=A@V/d-V;bend=-(L*N).sum(1)
    for _ in range(3):bend=.5*bend+.5*(A@bend)/d[:,0]
    bend/=np.std(bend)+1e-9;m,i,uv=unwrap(V,F,n);Q,ok=spread(raster(uv,i,np.c_[V[m],N[m],bend[m]].astype('f4'),n));p=Q[...,:3].reshape(-1,3).astype(float);nr=n_(Q[...,3:6].reshape(-1,3));bd=np.clip(Q[...,6].ravel(),-3,3)
    x,y,z=np.abs(p[:,0]),p[:,1],p[:,2];c=np.ones((len(p),3))*HIDE;dap=smooth(N1(p,9)+.4*N2(p,19),-.2,1.1);c=c*(1+.13*(dap-.5)+.05*N2(p,30)+.03*N3(p,90))[:,None]      # dappled, wet hide
    c=c*(1+.20*np.clip(bd,-2,1.8))[:,None]*np.where(bd[:,None]<0,1+np.clip(-bd,0,2)[:,None]*np.array([.00,-.03,-.06]),1)      # lighter on the ridges, darker and warmer in the hollows
    h=.00035*N3(p,120)+.0007*N2(p,60);vein=np.exp(-(N1(p+1.7,8.5)/.060)**2)*smooth(N2(p,4),-.3,.8);rough=.40+.07*N2(p,26)
    if kind=='body':
        leg=smooth(-y,-.80,-.62);h+=.0032*vein*(.35+.65*leg);c*=(1-.10*vein)[:,None];st=np.sin((x*np.sin(1.)+z*.8)*260+3.*N1(p,6));h+=.0007*st*smooth(y,.55,.75)*smooth(1.25-y,0,.2)      # veins, and the grain of the muscle
        low=smooth(-y,-.30,-.14);c=c*(1-low[:,None]*(.45 if STAR<3 else .30));hoof=smooth(.108-y,-.004,.004);ring=np.sin(y*420+.8*N1(p,9));c=c*(1-hoof[:,None])+{1:G_(48,41,34),2:G_(70,58,46),3:G_(50,37,28)}[STAR]*(1+.03*ring+.18*N1(p*[1,.12,1],34))[:,None]*hoof[:,None];h=h*(1-hoof)+hoof*.00015*ring;rough=rough-.10*hoof
        for yy,k in ((.452,1.),(.395,.7),(.165,1.),(.135,.8)):cr=np.exp(-((y-yy+.008*N1(p,12)-.05*(z-.33))/.0045)**2);c*=(1-.22*k*cr)[:,None];h-=.0014*k*cr      # folds at the joints
        a,b,i_=along(p);H,E_,S,X,I=scale(a,b);k=scaled(p,i_);back=smooth(-np.sin(a/AROUND*2*np.pi),.2,.95);sc=fish(i_,I,back)*(.58+.50*H)[:,None]*(1-.62*S)[:,None]*(1+.45*np.exp(-(E_/.05)**2))[:,None];small=smooth(k,.0,.55);k2=(k*(.75+.5*I)>.42)*1.;k2=nd.gaussian_filter(k2.reshape(n,n),.8).ravel()
        c=c*(1-k2[:,None])+sc*k2[:,None];h=h*(1-k2)+(.0100*H*small-.004*S)*k2;rough=rough*(1-k2)+(.30+.18*(1-H)+.2*S)*k2
    else:
        q=((p-POLL)@RH)/HK/SH;zz,yy=q[:,2],q[:,1];xx=np.abs(q[:,0]);muz=smooth(zz,.36,.43);c=c*(1-muz[:,None]*np.array([.42,.44,.44]));h+=.0011*vein*(1-muz);h-=.0010*smooth(N2(p,80)-.8,0,.7)*muz
        ed=np.hypot((zz-.160)/1.25,(yy-.020));dark=np.exp(-(np.maximum(ed-.026,0)/.012)**2)*(xx>.04);c*=(1-.62*dark)[:,None]
        for j in range(3):h-=.0022*np.exp(-((ed-.036-.009*j+.002*N1(p,20))/.0020)**2)*(xx>.04)*(1-.25*j);c*=(1-.20*np.exp(-((ed-.036-.009*j+.002*N1(p,20))/.0024)**2)*(xx>.04))[:,None]      # folds of the lid
        no=np.hypot(zz-.458,(yy+.018)*.9)*1.;c*=(1-.80*np.exp(-(no/.017)**2)*(xx>.030))[:,None];lip=np.exp(-((yy+.092)/.010)**2)*(zz>.2);c*=(1-.55*lip)[:,None]
        fl=smooth(yy,.02,.05)*np.exp(-(xx/.030)**2)*smooth(zz,.05,.12)*(STAR==2);c=c*(1+.22*fl)[:,None];wr=np.sin(zz*330+2.5*N1(p,14));h+=.0008*wr*muz*(yy>-.02)
    if STAR==1:g=smooth(N1(p,4.5)+.5*N2(p,11)+.6*smooth(-y,-.5,.0),.35,1.5)[:,None]*.45;c=c*(1-g)+G_(92,92,62)*g      # weed and silt dried on him
    X=Q[...,:3];nm=height_normal(h.reshape(n,n),X,1.15);save(np.clip(c,0,1).reshape(n,n,3),f'{tg}{name}-c.png');save(nm,f'{tg}{name}-n.png');rough=np.clip(rough,.24,.8);save(np.stack([np.ones(n*n),rough,(.45 if STAR==2 else .20)*np.ones(n*n)*(k2 if kind=='body' else 0)],-1).reshape(n,n,3),f'{tg}{name}-s.png',512)
    FG.tex[name]=dict(c=f'{tg}{name}-c.png',n=f'{tg}{name}-n.png',s=f'{tg}{name}-s.png',size=size,bumps=bumps,shine=256,q=88);FG.put('silk|'+name,V[m],i,uv,W[m],np.ones(3),N[m]);now('painted '+name)
hv,hf=S_['head'];jv,jf=S_['jaw'];ev,ef=S_['ear'];hb=lambda v:one('head',v)
hw=hb(hv);jw=one('jaw',jv)*smooth(((jv-POLL)@RH/HK/SH)[:,2],.10,.19)[:,None];jw=jw+hb(jv)*(1-jw.sum(1,keepdims=True))
_k=f'/tmp/horse-skin{STAR}.pkl'
if os.environ.get('KEEP')=='2' and os.path.exists(_k):FG.p,t=pickle.load(open(_k,'rb'));FG.tex.update(t)
else:
    paint([(bv,bf,bw)],'body',2048,1024,1024,'body');paint([(hv,hf,hw),(jv,jf,jw),(ev,ef,hb(ev)),(ev*[-1,1,1],ef[:,::-1],hb(ev))],'head',1024,576,576,'head');pickle.dump((FG.p,{k:FG.tex[k] for k in ('body','head')}),open(_k,'wb'))
# eyes
n=256;g=np.stack(np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,n)),-1);r=np.hypot(g[...,0],g[...,1]);an=np.arctan2(g[...,1],g[...,0]);fib=np.interp(an%6.283,np.linspace(0,6.283,200),rng.random(200));ir=G_(*{1:(70,44,24),2:(120,72,28),3:(150,86,26)}[STAR])*(.6+.6*fib[...,None])*(1.2-.6*smooth(r,.2,.8))[...,None];e=ir*(1-smooth(r,.80,.90))[...,None]+G_(26,16,12)*smooth(r,.80,.90)[...,None];pu=smooth(np.hypot(g[...,0]/1.35,g[...,1]),.26,.32)[...,None];e=e*(pu*.97+.03);gl=np.exp(-(((g[...,0]+.22)/.13)**2+((g[...,1]+.32)/.13)**2)**2)[...,None];save(e*(1-gl)+gl,tg+'eye-c.png');FG.tex['eye']=dict(c=tg+'eye-c.png',rough=.08,metal=0,size=128)
for m,c in zip((1,-1),EYE):
    b,bq=boss(ER,360,1.);out=n_(RH@np.array([m*.93,.10,.34]));s1=n_(np.cross([0,1.,0],out));u1=np.cross(out,s1);b=b[:,0:1]*s1+b[:,1:2]*u1+b[:,2:3]*out;uv=np.c_[b@s1,-(b@u1)]/(ER*1.25)*.5+.5;uv[(b@out)<0]=(.99,.5);FG.put('silk|eye',b+c,orient(b,bq),uv,'head')
# ------------------------------------------------------------------ the tail: one long sleeve of scales
n=512;a_,b_=np.meshgrid((np.arange(n)+.5)/n*6,(1-(np.arange(n)+.5)/n)*6);H,E_,S,X,I=scale(a_,b_)
def tile():
    best=np.zeros(a_.shape,bool);I=np.zeros(a_.shape)      # the same scales, numbered so the picture repeats
    for k in (-1,0):r=np.floor(b_)+k;o=.5*np.mod(r,2);c=np.floor(a_-o);x=(a_-c-.5-o)*2;on=(.5+.5*np.sqrt(np.clip(1-np.abs(x)**2.2,0,1))-(b_-r)/2>0)&~best;I=np.where(on,np.modf(np.abs(np.sin(np.mod(c,6)*12.99+np.mod(r,6)*78.23)*43758.5))[0],I);best|=on
    return I
I=tile();g_=lambda s_:(lambda b:b/b.std())(nd.gaussian_filter(rng.normal(size=(n,n)),s_,mode='wrap'));rib=np.sin(X*9)*smooth(H,.35,.6);v=(.62+.42*H)*(1-.62*S)*(1+.40*np.exp(-(E_/.05)**2))*(.80+.36*I)*(1+.03*g_(1)+.035*rib);tint=np.ones((n,n,3))
if STAR==3:q=np.modf(I*7.31)[0];tint=np.where((q>.80)[...,None],[1.30,1.10,.80],np.where((q<.14)[...,None],[.78,1.06,1.12],1.))
if STAR==2:q=np.modf(I*5.7)[0];tint=np.where((q>.82)[...,None],[1.05,.96,.84],np.where((q<.15)[...,None],[.86,.88,1.0],1.))
save(np.clip(v[...,None]*tint*.86,0,1),tg+'scale-c.png');h=nd.gaussian_filter(1.*H-.45*S+.02*rib+.015*g_(1.2),.8,mode='wrap');gx,gy=(np.roll(h,-1,1)-np.roll(h,1,1))*7,(np.roll(h,-1,0)-np.roll(h,1,0))*7;z=1/np.sqrt(1+gx**2+gy**2);save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),tg+'scale-n.png');save(np.stack([np.ones((n,n)),np.clip({1:.46,2:.24,3:.30}[STAR]+.25*S+.12*(1-H)+.03*g_(2),.15,.9),{1:.05,2:.65,3:.45}[STAR]*np.ones((n,n))],-1),tg+'scale-s.png')
FG.tex['scale']=dict(c=tg+'scale-c.png',n=tg+'scale-n.png',s=tg+'scale-s.png',size=512,bumps=512,shine=256)
def ring(i,a,off=0.):r=GI[i]+off;return LINE[i]+r*(np.cos(a)[:,None]*WI[i]*LA[i]+np.sin(a)[:,None]*DN[i])
ks=np.unique(np.r_[np.arange(JOIN-3,241,3),240]);nr=36;A_=np.linspace(0,2*np.pi,nr+1);X=np.vstack([ring(i,A_,.0045*smooth(i,JOIN-4,JOIN+3)-.001) for i in ks]);U=np.vstack([np.c_[A_/(2*np.pi)*AROUND/6,np.full(nr+1,ROWS[i]/6)] for i in ks]);C=np.vstack([fish(np.full(nr+1,i),np.full(nr+1,.55),smooth(-np.sin(A_),.2,.95))*1.12 for i in ks]);W=np.repeat(P.linew(ks),nr+1,0);m=nr+1;F=np.array([q for r in range(len(ks)-1) for j in range(nr) for q in ((r*m+j,r*m+j+1,r*m+m+j),(r*m+j+1,r*m+m+j+1,r*m+m+j))]);N=normals(X,F);cen=np.repeat(LINE[ks],m,0)
if ((X-cen)*N).sum()<0:F=F[:,::-1];N=-N
for r in range(len(ks)):N[r*m]=N[r*m+nr]=n_(N[r*m]+N[r*m+nr])
FG.put('metal|scale',X,F,U,W,C,N)
# raised plates: a mantle of big scales down his back, and a collar of them over the place where skin becomes fish
def plates(ii,aa,size,tilt,lift,tone=1.):
    ii=np.asarray(ii,int);p=np.array([ring(i,np.array([a]))[0] for i,a in zip(ii,aa)]);nn=n_(p-LINE[ii]);sz=np.array([GI[i] for i in ii])/.29;r=rng.random(len(ii));c=fish(ii,r,np.ones(len(ii))*.5)*tone;SM.scales(p,nn,TA[ii],P.linew(ii),(size[0]*sz**.75,size[1]*sz**.75),'metal|plate',c,vary=.06,lift=lift,tilt=tilt,rows=4,cols=3,point=1.)
FG.tex['plate']=dict(FG.tex['scale'],c=tg+'plate-c.png',n=None,s=None,rough={1:.5,2:.30,3:.34}[STAR],metal={1:.1,2:.8,3:.5}[STAR],size=64);save(np.clip(.86+.05*np.random.default_rng(1).normal(size=(64,64)),0,1)[...,None]*np.ones(3),tg+'plate-c.png')
ii=[];aa=[]
for r,k in enumerate(np.linspace(at(.0),226,{1:18,2:24,3:27}[STAR])):
    for o in ((-.5,.5) if r%2 else (-1,0,1)):ii.append(k);aa.append(-np.pi/2+o*.30)
plates(ii,aa,(.090,.120),.22,.004)
kk=np.linspace(at(-.02),232,{1:15,2:19,3:22}[STAR]);plates(kk,[-np.pi/2]*len(kk),({1:.050,2:.062,3:.070}[STAR],{1:.10,2:.145,3:.17}[STAR]),{1:.55,2:.80,3:.85}[STAR]*(1-.75*smooth(kk,165,215)),.006,{1:.85,2:.92,3:.9}[STAR])      # the crest, standing
now('tail')
# ------------------------------------------------------------------ fins and feathers, painted on two sheets
def sheet(file,cells,n=1024):
    out=np.zeros((n,n,4));hh=np.zeros((n,n));w=n//len(cells)
    for i,f in enumerate(cells):
        yy,xx=np.mgrid[0:n,0:w];u=(xx+.5)/w*2-1;v=(yy+.5)/n;c,a,h=f(u,v);out[:,i*w:(i+1)*w,:3]=c;out[:,i*w:(i+1)*w,3]=a;hh[:,i*w:(i+1)*w]=h
    save(np.clip(out,0,1),file+'-c.png');gx,gy=np.gradient(nd.gaussian_filter(hh,.8),axis=1)*6,np.gradient(nd.gaussian_filter(hh,.8),axis=0)*6;z=1/np.sqrt(1+gx**2+gy**2);save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),file+'-n.png')
FC={1:(G_(138,128,110),G_(80,72,62),G_(150,136,112)),2:(G_(116,58,124),G_(62,30,76),G_(190,124,56)),3:(G_(122,56,114),G_(62,28,72),G_(204,130,54))}[STAR]
def vane(seed,point,gold):
    r=np.random.default_rng(seed);nx=r.random((64,));sp=[(r.uniform(.35,.93),r.choice([-1,1]),r.uniform(.25,.55)) for _ in range(5)]
    def f(u,v):
        out=(.80+.18*smooth(v,0,.2))*np.sqrt(np.clip(1-np.clip((v-(1-point))/point,0,1)**{0:2}.get(0),0,1));bar=v*1.-np.abs(u)*.16;ed=out-np.abs(u);a=(ed>0)*1.
        for t,s,d in sp:a*=1-((np.abs(bar-t)<.010*(np.abs(u)/.8))&(np.sign(u)==s)&(np.abs(u)>1-d-.2))
        fine=np.sin(bar*620+np.sin(u*9+seed)*.8)*.5+.5;clump=np.interp((bar*22)%64,np.arange(64),nx);sh=np.exp(-(u/.045)**2)*(1-v*.5)
        c=FC[0]*(1-smooth(v,.0,.95)[...,None]*.25)+0;c=c*(.62+.24*fine+.34*clump)[...,None];c=c*(1-.55*smooth(-v,-.22,-.0)[...,None])+0;dk=smooth(np.abs(u),.35,.85)[...,None]*.35;c=c*(1-dk)+FC[1]*dk
        rim=np.exp(-(ed/.055)**2)*(smooth(v,.15,.5) if STAR>1 else .5);g=np.clip(rim*gold+sh*(.8 if STAR>1 else .5),0,1)[...,None];c=c*(1-g)+FC[2]*(.75+.35*fine[...,None])*g;return c,a,.55*fine+1.2*clump+3.2*sh-3*np.abs(u)**2+1.2*rim
    return f
sheet(tg+'feather',[vane(1,.30,.85),vane(2,.22,.75),vane(3,.40,.55),vane(4,.45,.9)]);FG.tex['feather']=dict(c=tg+'feather-c.png',n=tg+'feather-n.png',rough={1:.62,2:.40,3:.38}[STAR],metal=0,mask=1,size=512,bumps=512)
FI={1:(G_(92,94,74),G_(74,76,60),G_(132,126,98)),2:(G_(116,62,126),G_(128,120,128),G_(182,122,66)),3:(G_(122,58,112),G_(84,78,104),G_(208,136,62))}[STAR]
def fin(seed):
    r=np.random.default_rng(seed);nr=11;j=r.uniform(-.25,.25,nr+3)
    def f(u,v):      # v from the root out, u across; rays fan with the sheet
        q=(u*.5+.5)*nr;k=np.floor(q);x=q-k;ray=np.exp(-((x-.5)/.10)**2)+.5*np.exp(-((x-.5-.27*smooth(v,.3,.8))/.05)**2)+.5*np.exp(-((x-.5+.27*smooth(v,.3,.8))/.05)**2);end=.955+.05*j[np.clip(k.astype(int),0,nr+2)]-.16*np.abs(x-.5)**1.3*2*smooth(v,.5,1);a=((v<end)&(np.abs(u)<.985))*1.;fine=.5+.5*np.sin(q*37+3*np.sin(v*9+k))
        m_=smooth(v,.05,.75)[...,None];c=FI[1]*(1-m_)+FI[0]*m_;c=c*(.62+.22*fine+.25*(1-np.abs(x-.5)*2))[...,None];tip=smooth(v,.78,1.)[...,None]*.55;c=c*(1-tip)+FI[2]*tip*.9;g=np.clip(ray*.75,0,1)[...,None];c=c*(1-g*.7)+FI[2]*g*.7;return c,a,2.4*ray+.25*fine
    return f
sheet(tg+'fin',[fin(5),fin(6)],1024);FG.tex['fin']=dict(c=tg+'fin-c.png',n=tg+'fin-n.png',rough={1:.48,2:.32,3:.30}[STAR],metal=0,mask=1,size=512,bumps=384)
def leaf(mat,cell,cells,root,d,face,L,w,W,tone=1.,rows=7,cols=5,cup=.22,bend=.10,side=0.,wide=None):
    """one feather or fin: a cupped sheet. d which way it runs, face which way its good side looks, bend lifts the tip toward the face, side swings the tip across"""
    d=n_(d);face=n_(face-d*(face@d));lat=np.cross(face,d);t=np.linspace(0,1,rows);x=np.linspace(-1,1,cols);g=(.55+.45*smooth(t,0,.35)) if wide is None else wide(t);X=[];U=[];C=[];Wt=W(t) if callable(W) else np.repeat(np.atleast_2d(W),rows,0);WW=[]
    for i in range(rows):
        c=root+d*L*t[i]+face*(bend*L*t[i]**2)+lat*(side*L*t[i]**2);X.append(c+np.outer(x*w*.5*g[i],lat)-np.outer(cup*w*.5*g[i]*x*x,face));U.append(np.c_[(cell+.02+.96*(x*.5+.5))/cells,np.full(cols,.004+.99*t[i])]);C.append(np.full((cols,3),1.)*(.55+.45*smooth(t[i],0,.35))*tone);WW.append(np.repeat(Wt[i:i+1],cols,0))
    F=np.array([q for i in range(rows-1) for j in range(cols-1) for q in ((i*cols+j,i*cols+j+1,i*cols+cols+j),(i*cols+j+1,i*cols+cols+j+1,i*cols+cols+j))]);X=np.vstack(X);N=normals(X,F)
    if (N@face).sum()<0:F=F[:,::-1];N=-N
    FG.put(mat,X,F,np.vstack(U),np.vstack(WW),np.vstack(C),N)
# the flukes: two great lobes, one forward and up, one out and down to the floor
E=LINE[-1];T=n_(LINE[-1]-LINE[-8]);B_=np.array([.42,-.72,-.22]);B_=n_(B_-T*(T@B_));up=np.cross(T,B_);up=up*np.sign(up[1]);E,T,B_=E.copy(),T.copy(),B_.copy();FLUKE=(E,T,B_);FL={1:.52,2:.68,3:.84}[STAR];tail8=P.linew([240])[0]
for S,s_,cell in (('L',1,0),('R',-1,1)):
    wf=FG.bone(f'fin_{S}',1)[0];wt=lambda t:tail8[None]*(1-smooth(t,.0,.45))[:,None]+wf[None]*smooth(t,.0,.45)[:,None]
    for lay,(ang,L,wd,lf,tn) in enumerate(((.52,1.,.66,.0,1.),(.26,.66,.44,.014,1.08))):
        d=np.cos(ang)*T+np.sin(ang)*s_*B_;leaf('silk|fin',cell,2,E-T*.13+up*lf,d+up*.06,up,FL*L,FL*wd,wt,tn,rows=9,cols=9,cup=-.12,bend=.16 if s_<0 else .04,side=(-.24 if s_>0 else .24)*(1 if (np.cross(up,d)@B_)*1>0 else -1),wide=lambda t:.26+.74*smooth(t,0,.70))
b,bq=boss(1.,60,1.);b=b*[GI[-1]*WI[-1],GI[-1],.10];FG.put('metal|plate',LINE[-1]+b[:,0:1]*LA[-1]-b[:,1:2]*DN[-1]+b[:,2:3]*TA[-1],orient(b,bq)[:,::-1],None,tail8,fish(np.full(60,236),np.full(60,.5),np.zeros(60)))
for m in (1,-1):      # small fins wrap the root of the flukes above and below, so the sleeve of scales never shows its end
    for a in (-.42,0,.42):r=GI[-1]*WI[-1];leaf('silk|fin',0,2,E-T*r*1.5+up*m*r*.86+B_*np.sin(a)*r*.9,T*np.cos(a)+np.sin(a)*B_-up*m*.10,up*m,r*(4.6 if a else 5.4),r*2.1,lambda t:np.repeat(tail8[None],len(t),0),1.05,rows=6,cols=5,cup=.30,bend=-.10,side=0,wide=lambda t:.55+.45*smooth(t,0,.6))
now('fins')
# ------------------------------------------------------------------ wings
def wing(S,m):
    f=lambda v:np.array(v,float)*[m,1,1]
    tip,spn,dt,dr,PL,SL,k={1:((.385,1.41,-.42),(.93,.20,.25),(.06,-.72,-.68),(.10,-.42,-.90),(.60,.58),(.46,.34),.80),2:((.66,1.68,-.42),(.82,.12,.55),(.30,-.90,-.34),(.16,-.52,-.84),(1.02,.98),(.76,.50),1.12),3:((1.16,2.36,-.02),(.34,.10,.93),(.80,-.50,-.22),(.36,-.90,-.42),(1.06,1.18),(.94,.62),1.42)}[STAR]
    A=[np.array(J[f'wing_{S}_{i}']) for i in (1,2,3)];arm=curve([A[0]+f([-.07,-.05,.01])]+A+[f(tip)],61);sp=n_(f(spn));dt,dr=n_(f(dt)),n_(f(dr));b=[FG.bone(f'wing_{S}_{i}',1)[0] for i in (1,2,3)];ch=FG.bone('chest',1)[0]
    kn=[np.argmin(np.linalg.norm(arm-a,axis=1))/60 for a in A]
    def wt(u):a=smooth(u,0,kn[0]+.06);c=smooth(u,kn[1]-.09,kn[1]+.09);e=smooth(u,kn[2]-.09,kn[2]+.09);return ch*(1-a)+a*(b[0]*(1-c)+c*(b[1]*(1-e)+e*b[2]))
    X,F,U,N=tube(arm,np.interp(np.linspace(0,1,61),[0,.12,.45,.75,1],[.085,.078,.055,.042,.014])*k**.5,10,None,.8);uu=U[:,1];FG.put('hide|leather',X,F,U*[2,8],np.array([wt(u) for u in uu]),{1:G_(128,118,104),2:G_(80,46,86),3:G_(82,42,72)}[STAR],N)
    def dirn(t):d=dt*t+dr*(1-t)*1.;return n_(d-sp*(d@sp)*.75)      # t: 1 at the tip
    def row(n,u0,u1,L,wd,off,tone,cell,rows=7,cols=5,face=1,cup=.22,bend=-.06,j=.03,side=0.):
        for i in range(n):
            t=i/(n-1);u=u0+(u1-u0)*t;p=arm[int(round(u*60))];d=dirn(u)+rng.normal(size=3)*j*.5;l=np.interp(t,np.linspace(0,1,len(L)),L)*rng.uniform(.96,1.04);w=wt(u);leaf('silk|feather',cell if np.isscalar(cell) else cell[i%len(cell)],4,p+sp*off*k,d,sp*face,l,wd*k**.8*rng.uniform(.94,1.06),w,tone*rng.uniform(.90,1.10),rows,cols,cup,bend,side*m)
    q=k
    row({1:7,2:9,3:10}[STAR],1.,.60,(PL[0]*.80,PL[1],PL[1],PL[0]*.92),.135,-.006,.95,(0,1),8,5,bend=-.10,side=.05);row({1:6,2:8,3:10}[STAR],.58,.14,SL,.140,-.004,.92,(1,0),7,5)
    row({1:8,2:10,3:12}[STAR],.97,.14,(PL[0]*.50,PL[1]*.56,SL[0]*.60,SL[1]*.62),.120,.014,1.02,(1,2),6,3);row({1:9,2:12,3:14}[STAR],.96,.12,(PL[0]*.28,PL[1]*.33,SL[0]*.40,SL[1]*.44),.100,.030,1.08,(2,3),5,3)
    row({1:10,2:13,3:16}[STAR],.95,.08,(.14*q,.17*q,.17*q,.15*q),.082,.045,1.0,3,4,3,bend=.02);row({1:10,2:12,3:15}[STAR],.93,.05,(.08*q,.105*q,.11*q,.11*q),.070,.056,1.1,3,4,3,bend=.05)
    row({1:7,2:9,3:11}[STAR],.96,.14,(PL[0]*.46,PL[1]*.50,SL[0]*.55,SL[1]*.6),.130,-.020,.80,(1,2),5,3,-1);row({1:7,2:10,3:12}[STAR],.94,.10,(.18*q,.22*q,.20*q),.105,-.038,.86,(2,3),4,3,-1);row({1:7,2:10,3:12}[STAR],.92,.10,(.10*q,.12*q,.12*q),.09,-.050,.9,3,4,3,-1,bend=.05)
    if STAR>1:      # the leading edge, sheathed in gold and hooked at the end
        i0={2:27,3:22}[STAR];lead=n_(np.cross(n_(np.gradient(arm,axis=0)),sp));lead=lead*np.sign((lead@-dt).mean());C=(arm+lead*np.interp(np.linspace(0,1,61),[0,.45,.8,1],[.055,.05,.03,.0])[:,None]*k**.5)[i0:];nC=len(C)
        if STAR==3:e=C[-1];C=np.vstack([C,bez([e,e+f([.03,.09,.02]),e+f([-.02,.19,.07]),e+f([-.12,.23,.12])],9)[1:]])
        t=np.linspace(0,1,len(C));R=np.interp(t,[0,.12,.6,.85,1],[.012,.034,.036,.030,.004] if STAR==3 else [.008,.024,.030,.030,.012])*1.25;X,F,U,N=tube(C,R,10,lambda v,a:.05*np.sin(v*70+2.5*np.cos(a))+.10*np.cos(3*a),.85);us=np.minimum(i0/60+U[:,1]*(1-i0/60)*len(C)/nC,1.);FG.put('metal|metal',X,F,U*[2,9],np.array([wt(u) for u in us]),GOLD if STAR==3 else BRONZE*.95,N)
for S,m in (('L',1),('R',-1)):wing(S,m)
now('wings')
# ------------------------------------------------------------------ mane
allv=np.vstack([bv,hv]);allf=np.vstack([bf,hf+len(bv)]);tree=bvh(allv,allf)
def lock(root,nor,d,L,w,W,seed,rows=9,sides=7,thick=.55,fall=.35,wave=.10,tone=np.ones(3),tipc=None,mat='silk|hair',clear=.25,tw=5.2):
    r=np.random.default_rng(seed);d=n_(d);p=root-nor*.010;pts=[p.copy()];nn=nor.copy();ns=[nn];st=L/(rows-1);ph=r.uniform(0,6.28)
    for s in range(rows-1):
        d=n_(d+np.array([0,-1,0])*fall/rows*1.7);p=p+d*st;h=tree.find_nearest(tuple(p))
        if h[0] is not None:
            q=np.array(h[0]);m=np.array(h[1]);g=(p-q)@m;need=w*clear
            if g<need and np.linalg.norm(p-q)<.12:p=p+m*(need-g);d=n_(d-m*min(0,d@m));nn=n_(nn*.6+m*.4)
        pts.append(p.copy());ns.append(nn)
    pts=np.array(pts);t=np.linspace(0,1,rows);T=n_(np.gradient(pts,axis=0));lat=n_(np.cross(T,np.array(ns)));up_=np.cross(lat,T);pts=pts+(lat*np.sin(t*tw+ph)[:,None]+up_*.6*np.cos(t*tw+ph)[:,None])*(wave*L*t)[:,None];R=w*.5*np.where(t<.35,.60+.40*np.sin(t/.35*np.pi/2),np.cos((t-.35)/.65*np.pi/2)**.75)+.0012
    X,F,U,N=tube(pts,R,sides,lambda v,a:.16*np.cos(3*a+ph+v*3),thick,u0=lat[0]);v=U[:,1];sh=(.50+.50*smooth(v,0,.40))*(1+.16*np.cos(3*U[:,0]*6.283+ph+v*3));c=np.asarray(tone)[None]*(1-smooth(v,.45,1.)[:,None])+np.asarray(tone if tipc is None else tipc)[None]*smooth(v,.45,1.)[:,None];WW=W(v) if callable(W) else W;FG.put(mat,X,F,np.c_[U[:,0]*2+r.random(),v*L*3.5+r.random()],WW,c*sh[:,None],N);return pts
MC={1:(G_(96,84,60),G_(146,130,96)),2:(G_(118,54,138),G_(190,110,180)),3:(G_(236,216,196),G_(255,248,238))}[STAR]
if STAR==3:a=np.asarray(Image.open('hair-c.png')).astype(float)/255;save(a*.55+.45,tg+'foam-c.png');FG.tex['hair'].update(c=tg+'foam-c.png',rough=.38)
crest=lambda k:LINE[k]-DN[k]*GI[k]
hank=lambda k:np.array([np.exp(-((k-c)/26)**2) for c,_ in MANE]);TIPS=[]
def mw(k):      # roots hold to the neck, ends follow the hanks
    h=hank(k);h/=h.sum();r=P.linew([k])[0] if k>8 else FG.bone('head',1)[0];a=sum(h[i]*FG.bone(f'mane_{i+1}_1',1)[0] for i in range(3));b=sum(h[i]*FG.bone(f'mane_{i+1}_2',1)[0] for i in range(3));return lambda v:r[None]*(1-smooth(v,.05,.35))[:,None]+(a[None]*(1-smooth(v,.35,.8))[:,None]+b[None]*smooth(v,.35,.8)[:,None])*smooth(v,.05,.35)[:,None]
big={1:.78,2:1.,3:1.22}[STAR];q=0
for lay,(n,ox,L,w) in enumerate((({1:12,2:15,3:15}[STAR],.075,.36,.082),({1:11,2:14,3:14}[STAR],.045,.46,.080),({1:9,2:12,3:12}[STAR],.006,.52,.074))):
    for m in (1,-1):
        for i in range(n):
            k=int(np.clip(3+(94-3)*(i+.5*(lay%2)+rng.uniform(-.2,.2))/n,2,96));c=crest(k);nn=n_(-DN[k]+np.array([m*ox*16,0,0]));h=tree.ray_cast(tuple(c+nn*.3+[m*ox,0,0]),tuple(-nn),.6);c=np.array(h[0]) if h[0] is not None else c
            d=np.array([m*([.62,.50,.16][lay]+rng.uniform(-.1,.1)),[-.42,.12,.70][lay]+.25*(1-k/96),[-.62,-1.,-1.05][lay]]);t_=rng.uniform(.85,1.12);col=MC[0]*rng.uniform(.82,1.15)
            if STAR==1 and rng.random()<.24:col=G_(116,126,50)*rng.uniform(.8,1.1)      # sea-weed
            pt=lock(c,nn,d,L*big*rng.uniform(.8,1.15)*(1.12-.35*abs(k/96-.45)),w*big**.7*t_,mw(k),q,fall={1:.95,2:.50,3:.36}[STAR]*[1.5,1.,.8][lay],wave={1:.05,2:.10,3:.11}[STAR],tone=col,tipc=MC[1]*rng.uniform(.9,1.1) if col is not None and not(STAR==1 and col[1]>col[0]) else col);TIPS.append((pt[-1],pt[-1]-pt[-3],k));q+=1
for i in range(12):      # over the poll, so no bare skin shows behind the ears
    a=(i-5.5)/5.5;c=np.array(_o((a*.060,.090-.03*a*a,-.03-.045*(i%2))));lock(c,n_(np.array([a*.8,1,-.1])),np.array([a*.8,.35,-.9]),.26*big*rng.uniform(.85,1.15),.066,mw(6),850+i,fall=.7,wave=.09,tone=MC[0]*rng.uniform(.85,1.1),tipc=MC[1])
for i in range({1:7,2:10,3:10}[STAR]):      # forelock
    x=(i/({1:6}.get(STAR,9))-.5)*.10;h=np.array(_o((x,.085,.045)));lock(h,n_(RH@np.array([x*4,1.,.1])),RH@np.array([x*7+rng.uniform(-.2,.2),.42,1.]),{1:.22,2:.27,3:.26}[STAR]*rng.uniform(.8,1.2),.050,FG.bone('head',1)[0],900+i,rows=8,fall=.75,wave=.12,tone=MC[0]*rng.uniform(.85,1.1),tipc=MC[1],clear=.40)
for S,m in (('L',1),('R',-1)):      # feather at the fetlocks
    for i in range(7):a=np.pi*(.62+.76*i/6);c=np.array([m*.150+.052*np.sin(a)*1.,.165,.318+.058*np.cos(a)*-1*-1]);lock(c,n_(np.array([np.sin(a),0,np.cos(a)])),np.array([np.sin(a)*.4,-.8,np.cos(a)*.55]),.11*rng.uniform(.85,1.15),.036,FG.bone(f'fore_{S}_3',1)[0],950+i,rows=5,sides=6,fall=.2,wave=.05,tone=HIDE*.62,tipc=HIDE*.95)
now('mane')
if STAR==1:      # weed trailing off his neck and chest
    for i in range(15):
        m=1 if i%2 else -1;k=int(rng.uniform(30,96));c=crest(k)+np.array([m*.09,-.05,rng.uniform(-.02,.10)]);h=tree.find_nearest(tuple(c));L=rng.uniform(.30,.60);lock(np.array(h[0]),np.array(h[1]),np.array([m*.55,-.6,-.1]),L,rng.uniform(.030,.050),bw[cKDTree(bv).query(h[0])[1]],700+i,rows=10,sides=5,thick=.20,fall=2.2,wave=.035,tone=G_(92,96,44)*rng.uniform(.7,1.1),tipc=G_(128,112,56),clear=.30,tw=11)
if STAR==3:      # foam thrown off the ends, and murex shells caught in the roots
    for p,d,k in TIPS:
        w=mw(k)(np.array([1.]))[0]
        if rng.random()<.8:lock(p-d*.6,n_(np.cross(d,[1.,.2,0])),d+rng.normal(size=3)*.03,rng.uniform(.10,.20),.020,w,int(rng.integers(1e8)),rows=6,sides=5,thick=1.,fall=.1,wave=.22,tone=MC[1],tipc=np.ones(3)*.97,tw=9)
        for _ in range(2):r=rng.uniform(.006,.014);b,bq=boss(r,12,1.);FG.put('silk|hair',b+p+n_(d)*rng.uniform(.03,.13)+rng.normal(size=3)*.045,bq,None,w,np.ones(3)*.95)
    def murex(c,ax,s,W,seed):
        r=np.random.default_rng(seed);ax=n_(ax);u=n_(np.cross(ax,[.3,1,.2]));v=np.cross(ax,u);SM.lathe([(-.075*s,.0),(-.055*s,.012*s),(-.03*s,.022*s),(-.02*s,.020*s),(.002*s,.036*s),(.012*s,.033*s),(.035*s,.046*s),(.055*s,.036*s),(.085*s,.012*s),(.13*s,.004*s)],c,ax,'silk|plate',W,G_(196,122,116)*r.uniform(.85,1.1),10)
        for j,(h,R,n,l) in enumerate(((-.022,.020,5,.030),(.008,.032,7,.050),(.040,.042,8,.062),(.075,.018,5,.040))):
            for i in range(n):a=6.283*(i+.5*(j%2))/n+r.uniform(-.1,.1);o=np.cos(a)*u+np.sin(a)*v;b=c+ax*h*s+o*R*s*.8;X,F,U,N=tube(bez([b,b+o*l*s*.6,b+o*l*s-ax*l*s*.35],4),np.array([.009,.0065,.0035,.0005])*s,4);FG.put('silk|plate',X,F,U,W,np.where(U[:,1:2]>.5,G_(238,190,170),G_(186,104,108)),N)
    FG.tex['plate']['rough']=.36
    for m in (1,-1):
        for i,k in enumerate((12,30,46,60,74,88,100)):c=crest(k)+np.array([m*.10,-.045-.012*i,.055]);h=tree.find_nearest(tuple(c));murex(np.array(h[0])+np.array(h[1])*.030,np.array([m*.5,.35,-.8])+rng.normal(size=3)*.35,rng.uniform(1.0,1.5),P.linew([k])[0],i*7+m+1)
now('dressed')
body_=Surface(bv,bf,bw)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'seahorse_gear.py')).read()) if STAR>1 else None
def settle(n=16,far=.20):
    al=[(k,q) for k,l in FG.p.items() for q in l if not any(z in k for z in ('hair','feather','fin'))];tr=bvh(np.vstack([q[0] for k,q in al]),np.vstack([q[1]+o for (k,q),o in zip(al,np.r_[0,np.cumsum([len(q[0]) for k,q in al])[:-1]])]))
    for k,l in FG.p.items():
        for i,(X,F,N,U,W,C) in enumerate(l):a=ambient(X,N,F,[tr],n,far);l[i]=(X,F,N,U,W,np.asarray(C)*(.36+.64*np.clip(a*1.25,0,1))[:,None]**np.array([.90,1.05,1.12]))
if not os.environ.get('QUICK'):settle()
# small enough for a full board: the pictures, trimmed to the guide's limits
SZ=dict(body=(768,{1:640,2:768,3:768}[STAR]),head=(512,512),scale=(512,384),feather=(512,384),fin=(384,256),hair=(256,256) if STAR==1 else (384,384),metal=(384,256),prow=(512,512))
for k,(a,b) in SZ.items():
    if k in FG.tex:FG.tex[k].update(size=a,bumps=b)
FG.out();json.dump(dict(up=P.UP,order=P.B,tips=[(FLUKE[0]+FL*(np.cos(.52)*FLUKE[1]+s_*np.sin(.52)*FLUKE[2])).tolist() for s_ in (1,-1)],girth=[float(GI[k]) for k in P.T]),open(FG.tag+'-bones.json','w'));now('done')
