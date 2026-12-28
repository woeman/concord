# The Shamir (ancient Israel): the worm that cut the stones of the Temple. On a split stone; on the blocks it has cut; round a tower it is cutting.
# python shamir.py STAR      (QUICK=1 leaves out the soft shading; KEEP=1 keeps the carved pieces)
import bpy,sys,os,time,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from laid import *
from gear import *
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True)
N1,N2,N3=Noise(4),Noise(19),Noise(37);B=['root','hips'];UPS={'root':None,'hips':'root'};J={'root':np.zeros(3),'hips':A_([0,{1:.30,2:.40,3:.80}[STAR],0])}
def bone(n,at,up='root'):B.append(n);UPS[n]=up;J[n]=A_(at,float)
r_={1:.120,2:.158,3:.196}[STAR];HS={1:.63,2:.78,3:.95}[STAR];KEEP=os.environ.get('KEEP')
def kept(name,make):
    f=f'/tmp/shamir-{name}.pkl'
    if KEEP and os.path.exists(f):return pickle.load(open(f,'rb'))
    q=make();pickle.dump(q,open(f,'wb'));return q
# ------------------------------------------------------------------ what it lies on
if STAR==1:      # a boulder, split clean through
    rg=np.random.default_rng(3);PL=[(n_(A_([rg.normal(),rg.normal()*.8+.10,rg.normal()])),rg.uniform(.66,.86)) for _ in range(24)]
    split=lambda p:p[...,0]*.90+p[...,2]*.38+.030*N1(p,2.6)+.014*N2(p,8.)-.03
    side_=lambda p:p[...,2]*.80-p[...,0]*.42+p[...,1]*.25+.035*N2(p,2.4)+.014*N1(p,9.)-.02
    third=lambda p:p[...,1]*.85-p[...,0]*.35+.040*N1(p,2.1)+.014*N3(p,8.)-.20
    def breaks(p,n,k,seed):      # broken faces: every cell of the stone has a slope of its own
        g=np.random.default_rng(seed);c=g.uniform(-.7,.7,(n,3));t=n_(g.normal(size=(n,3)))*g.uniform(.3,1.,(n,1));q=p.reshape(-1,3);i=cKDTree(c).query(q+.012*np.stack([N1(q,6.),N2(q,6.),N3(q,6.)],1),workers=4)[1];return (((q-c[i])*t[i]).sum(1)*k).reshape(p.shape[:-1])
    def rock(p):
        q=(p-A_([0,.25,-.02],f4))/A_([.62,.42,.50],f4);d=np.full(p.shape[:-1],-9.,f4)
        for n,k in PL:d=np.maximum(d,q@n.astype(f4)-k)
        d=d*.42+breaks(p,46,.24,3)+breaks(p,420,.17,4)+.0012*N2(p,24.);d0=d
        for c,w,deep in ((side_,.011,.10),(third,.008,.07)):d=np.maximum(d,-np.maximum(np.abs(c(p))-w*(.5+.9*np.clip(N3(p,3.)+.6,0,1.4)),-(d0+deep)))
        return np.maximum(d,.004-p[...,1]).astype(f4)
    half=lambda m:(lambda p:np.maximum(rock(p),(m*-split(p)+.014+.040*np.clip(p[...,1],0,1)).astype(f4)))
    HV=kept('halves',lambda:[mesh(half(m),(-.70,-.02,-.62),(.70,.72,.62),.0085,11500) for m in (1,-1)]);tree=bvh(np.vstack([v for v,f in HV]),np.vstack([HV[0][1],HV[1][1]+len(HV[0][0])]))
    bone('half_1',[.25,.02,.05]);bone('half_2',[-.25,.02,-.05]);now('stone')
    P=curve([[1.50,0,-.50],[1.12,0,-.34],[.80,0,-.14],[.56,0,.03],[.36,0,.03],[.17,0,-.10],[-.02,0,-.13],[-.17,0,-.02],[-.19,0,.12]],160);y=[]
    for x,_,z in P:
        h=[tree.ray_cast((x+dx,2.,z+dz),(0,-1,0))[0] for dx,dz in ((0,0),(.05,0),(-.05,0),(0,.05),(0,-.05))];y.append(max([q[1] for q in h if q is not None] or [0.]))
    P[:,1]=nd.gaussian_filter1d(A_(y),7,mode='nearest')+r_*.86;SN=Laid('',P,UP,[-.20,P[-1,1]+.29,.44],(-6,-8,0),r_,1.50,14,.55,.50)
if STAR==2:
    S_=.285;BL=[(x*S_*1.10,S_/2,z*S_*1.08,0) for x in (-1.5,-.5,.5,1.5) for z in (-1,0,1)]+[(-.36,S_/2,.62,20),(.30,S_/2,.65,-12),(-.70,S_/2,.40,8)]+[(x*S_*1.07,S_*1.5,z*S_*1.07,(x*7+z*13)*1.3) for x in (-1,0,1) for z in (-.52,.52)]+[(-.02,S_*2.42,-.02,38),(.50,S_*1.62,-.05,30),(-.30,S_*1.66,.50,34)]
    for i,b in enumerate(BL):bone(f'block_{i+1}',b[:3])
    h=S_*2+r_*.92;SN=Laid('',curve([[-1.10,r_,-.62],[-1.02,r_,-.20],[-.80,r_*1.0,.22],[-.60,.40,.36],[-.42,h*.93,.18],[-.36,h,-.12],[-.10,h,-.34],[.22,h,-.27],[.36,h,.00],[.22,h+.02,.23],[-.02,h+.08,.29]],260),UP,[-.04,1.36,.42],(16,-10,0),r_,2.62,17,.62,.62)
if STAR==3:
    RT,CH,NB=.43,.172,12;CUT={};ys=[];y=0.
    FL=lambda i:.115 if i>=10 else .06 if i==9 else 0
    for i in range(12):y+=CUT.get(i,0);ys.append(y);y+=CH
    for i in range(12):
        for k in range(4):a=(k+.5)*tau/4+(i%2)*tau/24;R=(RT+FL(i))-.07;bone(f'c{i}_{k}',[np.sin(a)*R,ys[i]+CH/2,np.cos(a)*R])
    bone('core',[0,.1,0])
    for c in CUT:bone(f'cut_{c}',[0,ys[c],0])
    rg=np.random.default_rng(6);LOOSE=[]
    for i in range(13):a=i*2.39996;k=.72+.26*rg.random();LOOSE.append((np.sin(a)*k,.12+1.05*rg.random()**1.3 if i>5 else .055,np.cos(a)*k,rg.uniform(.085,.15) if i>5 else rg.uniform(.10,.14)))
    for i,q in enumerate(LOOSE):bone(f'loose_{i+1}',q[:3])
    a=np.linspace(np.radians(-75-360*2.15),np.radians(-75),420);f=np.clip((a-a[0])/(a[-1]-a[0]),0,1);R=RT+r_*1.02;y=np.interp(f,[0,.40,1.],[r_,r_*1.02,1.36]);y=nd.gaussian_filter1d(y,14,mode='nearest');SN=Laid('',np.stack([np.sin(a)*R,y,np.cos(a)*R],1),np.stack([np.sin(a),0*a+.25,np.cos(a)],1),[-.52,1.80,.70],(6,14,0),r_,5.35,26,.50,.52)
SN.J=J;SN.bones(B,UPS,J,[0,-.42*r_,1.18*r_])
FG=Figure(f'sh{STAR}',B,J);SM=Smith(FG,B,1.4);stuffs(FG.tex,seed=5,tag=FG.tag+'-');SP=SN.S;L=SP.L;now(f'{len(B)} bones')
# ------------------------------------------------------------------ the worm: one skin from the tip of its tail to its lip and a little way down its throat, and one picture the whole length of it
HL=r_*2.05;THR=r_*.9;LT=L+HL+THR;NU=512;NV=int(round(LT/(tau*r_)*NU/64)*64);HJ=J['head'];R0=SN.R0
def fields(seed=5):      # its folds, and the light that lies inside it, over the whole of it: down is along it, across is round it (the back in the middle)
    r=np.random.default_rng(seed);g=lambda s_:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(NV,NU)),s_,mode=('nearest','wrap')));a=np.abs((np.arange(NU)+.5)/NU-.5)[None]*tau;sm=(np.arange(NV)+.5)[:,None]/NV*LT;sp=r_*(.215-.06*smooth(sm,L-.2*r_,L+HL));ph=np.cumsum(np.ones((NV,1))*LT/NV/sp,0)+.75*g((60,70))+.26*g((14,30));f=ph%1;w=np.abs(f-.5)*2;fold=1-smooth(w,.40,1.)**1.2*np.clip(np.maximum(.66+.36*g((26,44)),.80*smooth(sm,L-r_*.5,L+HL*.2)),.15,1.1)      # full between, sharp at the crease
    half=np.exp(-((np.abs((ph*1.0+.5+.2*g((20,60)))%1-.5))/.05)**2)*smooth(g((30,60)),.1,1.1);H=fold*(.82+.16*g((18,50)))-.30*half+.05*g((3,6))+.014*g(1.6)
    big=g((58,40));mid=g((26,16));fibre=1-np.abs(g((34,5)))*.9;belly=smooth(a,.10,1.55);inside=np.clip(smooth(nd.gaussian_filter(big*.95+mid*.6,(9,7)),-.95,1.45)*(.34+.66*belly)*(.80+.28*np.clip(fibre,-.6,1)),0,1);return a,sm,fold,half,H,big,mid,inside,g
A0,SM,FOLD,HALF,HT,BIG,MID,INS,g_=fields()
def paint():
    lit=INS*(.84+.16*FOLD);t=np.clip(.38+.18*FOLD+.10*MID+.25*INS,0,1)[...,None];back=(1-smooth(A0,.5,1.7))[...,None];c=A_([.030,.175,.070])*(1-t)+A_([.135,.500,.200])*t;c=c*(1-.26*back)
    wet=(np.exp(-((FOLD-.80)/.16)**2)*smooth(g_((26,40)),-.4,1.3)*(1-smooth(A0,1.2,2.2)))[...,None]*.34;c=c*(1-wet)+A_([.60,.74,.30])*wet
    e=A_([.022,.150,.050])*(.70+.30*FOLD)[...,None]+A_([.10,.62,.20])*lit[...,None]+A_([.17,.26,.10])*(lit[...,None]**3)+A_([.13,.17,.03])*wet
    # hardly a face: two dark places under the skin, and the throat behind the lip
    eye=np.exp(-(((A0-1.0)*r_*.8)/(r_*.17))**2-((SM-(L+HL*.50))/(r_*.17))**2);dk=np.clip(eye*.80,0,.58)[...,None];lip_=np.exp(-((SM-(L+HL))/(r_*.075))**2)[...,None]*.6;c=c*(1-dk)*(1-lip_);e=e*(1-dk)*(1-lip_);th=smooth(SM,L+HL+r_*.22,L+HL+r_*.6)[...,None]*np.ones((1,NU,1));c=c*(1-th)+A_([.10,.42,.14])*th;e=e*(1-th)+A_([.34,.95,.36])*th
    e=e*{1:.90,2:.95,3:.86}[STAR];pm=tau*r_/NU;hh=HT*.030*r_/pm*.85;gx=(np.roll(hh,-1,1)-np.roll(hh,1,1))*.5;gy=np.gradient(hh,axis=0);z=1/np.sqrt(1+gx**2+gy**2);f=FG.tag+'-glass';save(np.clip(c,0,1),f+'-c.png');save(np.clip(nd.gaussian_filter(e,(1.,1.,0)),0,1),f+'-e.png');save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),f+'-n.png');ro=np.clip(.27+.24*(1-FOLD)+.05*MID+.5*eye,.2,.8);save(np.stack([np.ones_like(ro),ro,0*ro],-1),f+'-s.png');m=int(min(2048,NV));FG.tex['glass']=dict(c=f+'-c.png',n=f+'-n.png',s=f+'-s.png',e=f+'-e.png',rough=1,metal=0,size=m,bumps=m,shine=512,q=90)
paint();now('skin painted')
def thick(s):s=np.asarray(s,float);e=np.clip(s/(r_*2.6),0,1);return r_*np.sqrt(np.clip(1-(1-e)**2,0,1))**.85*np.interp(s/L,[0,.12,.32,.62,.82,.93,1.],[.60,.82,1.,1.07,1.01,.94,.90])
def body(sides,step):
    HD=[(0,.90),(.18,.91),(.36,.88),(.54,.80),(.70,.69),(.83,.56),(.92,.42),(.975,.26),(1.,.13)];q=np.unique(np.r_[r_*np.geomspace(.01,.5,9),np.arange(r_*.6,L,step*r_),L]);R=thick(q);u=np.linspace(0,1,34)[1:];qh=L+HL*np.interp(u,[0,.6,1],[0,.70,1.]);Rh=r_*PchipInterpolator(*zip(*HD))((qh-L)/HL);qt=L+HL+THR*np.array([.06,.2,.45,1.]);Rt_=r_*np.array([.07,.13,.30,.30]);zs=np.r_[q,qh,L+HL-THR*np.array([.02,.10,.30,.62])];qa=np.r_[q,qh,qt];R=np.r_[R,Rh,Rt_];fw=R0@A_([0,0,1.]);up=R0@A_([0,1.,0])
    P=np.vstack([SP.at(q),HJ+(zs[len(q):]-L)[:,None]*fw-up*(np.clip((zs[len(q):]-L)/HL,0,1)**2)[:,None]*r_*.20]);T=np.vstack([n_(np.stack([np.interp(q,SP.t,SP.T[:,i]) for i in range(3)],-1)),np.tile(fw,(len(R)-len(q),1))]);D=np.vstack([np.stack([np.interp(q,SP.t,SP.D[:,i]) for i in range(3)],-1),np.tile(up,(len(R)-len(q),1))]);D=n_(D-T*(D*T).sum(1,keepdims=True));S=np.cross(T,D)
    a=np.linspace(-np.pi,np.pi,sides+1);n=len(R);cy,cx=(np.repeat(qa/LT*NV-.5,sides+1),np.tile((a/tau+.5)*NU-.5,n));h=nd.map_coordinates(nd.gaussian_filter(np.pad(HT,((0,0),(8,8)),mode='wrap'),1.2),[cy,cx+8],order=1,mode='nearest').reshape(n,-1);h[:,-1]=h[:,0];amp=.034*r_*smooth(qa/r_,.2,1.2)*(1-smooth(qa,L+HL*.93,L+HL));flat=1-.62*smooth(qa,L+HL*.80,L+HL)*(1-.5*smooth(qa,L+HL,L+HL+THR))      # the mouth is a short slit
    rr=R[:,None]+amp[:,None]*(h-.72);V=(P[:,None]+rr[...,None]*(np.cos(a)[None,:,None]*D[:,None]*flat[:,None,None]+np.sin(a)[None,:,None]*S[:,None]*(1+.55*(1-flat[:,None,None])))).reshape(-1,3);m=sides+1;U=np.stack(np.broadcast_arrays((a/tau+.5)[None],(qa/LT)[:,None]),-1).reshape(-1,2);i=np.arange((n-1)*m).reshape(-1,m)[:,:-1].ravel();F=np.vstack([np.c_[i,i+m,i+1],np.c_[i+1,i+m,i+m+1]]);N=normals(V,F);k=len(q)*m
    if (N[:k]*(V[:k]-np.repeat(P[:len(q)],m,0))).sum()<0:F=F[:,::-1];N=-N
    for j in range(n):N[j*m]=N[j*m+sides]=n_(N[j*m]+N[j*m+sides])
    return V,F,U,np.repeat(qa,m),N,np.tile(np.abs(a),n)
V,F,U,q,N,av=body({1:34,2:34,3:30}[STAR],{1:.044,2:.048,3:.056}[STAR]);W=SN.weigh(np.minimum(q,L),B);jw=smooth(q,L+HL*.60,L+HL*.80)*smooth(av,1.35,1.85);W=W*(1-jw)[:,None];W[:,B.index('jaw')]+=jw;FG.put('silk|glass',V,F,U,W,np.ones(3),N);now(f'worm {len(F)}')
# ------------------------------------------------------------------ the stone
STONE=(.60,.415,.285)
FG.tex['block']=stonepic(FG.tag+'-block',STONE);rb=np.random.default_rng(12)
def put(size,W,seed,f=lambda p:p,bevel=.010,tone=None,fine=False):P,F,U,N=(hewn if fine else cutblock)(size,f,bevel,seed);FG.put('hide|block',P,F,U,FG.bone(W,1),(tone or rb.uniform(.86,1.08))*A_([1.,rb.uniform(.96,1.02),rb.uniform(.92,1.04)]),N)
yaw=lambda a:A_([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]])
if STAR==1:
    for (v,f),b in zip(HV,('half_1','half_2')):
        nr=normals(v,f);ix,f2,uv=boxmap(v,f,1.9);p=v;cr=np.minimum(np.abs(side_(p))/.022,np.abs(third(p))/.018);s_=np.abs(split(p));c=np.ones((len(p),3))*(1+.07*N1(p,3.)+.05*N2(p,9.))[:,None]*(.93+.14*nr[:,1:2]);c=c*(1-.55*np.exp(-cr**2))[:,None];g=np.exp(-(s_/.055)**2)[:,None];c=c*(1-g)+c*A_([.62,1.06,.60])*g;FG.put('hide|block',v[ix],f2,uv,b,c[ix],nr[ix])
    # the light down in the split: a sheet well inside the stone, brightest at its heart
    n=256;y,x=np.mgrid[0:n,0:n]/n;w=Noise(3)(np.stack([x*4,y*9,0*x],-1).astype(f4),1.);k=np.clip(np.exp(-((x-.55)/.26)**2-((y-.45)/.34)**2)*(.75+.35*w),0,1)[...,None];save(np.clip(k*A_([.12,.85,.20])+k**3*A_([.5,.2,.4]),0,1),FG.tag+'-seam-e.png');save(np.zeros((n,n,3))+.01,FG.tag+'-seam-c.png');FG.tex['seam']=dict(c=FG.tag+'-seam-c.png',e=FG.tag+'-seam-e.png',rough=.8,metal=0,size=128,two=1)
    gy,gz=np.meshgrid(np.linspace(.01,.62,26),np.linspace(-.5,.5,40),indexing='ij');p=np.stack([0*gy,gy,gz],-1).reshape(-1,3)
    for _ in range(12):p[:,0]-=split(p)/.9
    ok=rock(p.astype(f4))<-.035;i=np.arange(26*40).reshape(26,40);f=np.vstack([np.c_[i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[:-1,1:].ravel()],np.c_[i[:-1,1:].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel()]]);f=f[ok[f].all(1)];FG.put('silk|seam',p,f,np.c_[p[:,2]+.5,1-p[:,1]/.62],'hips',np.ones(3),np.tile(n_(A_([.9,0,.38])),(len(p),1)));now('boulder')
    for i in range(12):a=rb.uniform(-2.4,2.4);k=rb.uniform(.56,.70);s=rb.uniform(.03,.075);M=yaw(rb.uniform(0,3));put((s,s*.8,s),'root',i,lambda p:p@M.T+[np.sin(a)*k,s*.4,np.cos(a)*k*.9],.006)
if STAR==2:
    for i,(x,y,z,a) in enumerate(BL):
        M=yaw(np.radians(a+rb.uniform(-7,7)));t=[0,0]
        if i>=len(BL)-3:e=np.radians({len(BL)-1:33,len(BL)-2:24}.get(i,17));M=M@A_([[1,0,0],[0,np.cos(e),-np.sin(e)],[0,np.sin(e),np.cos(e)]])
        put((S_*.97,)*3,f'block_{i+1}',i,lambda p:p@M.T+[x,y,z],.007,fine=True)
    for i in range(12):a=rb.uniform(0,tau);k=rb.uniform(.74,.88);s=rb.uniform(.035,.07);M=yaw(a);put((s,)*3,'root',50+i,lambda p:p@M.T+[np.sin(a)*k,s/2,np.cos(a)*k],.006)
if STAR==3:
    GONE={(5,11),(5,0),(6,11),(4,0),(7,10),(8,10),(8,9),(2,1),(2,0),(1,1),(6,2),(5,3),(4,7),(5,7),(5,8),(7,5),(3,9),(9,1)};LOOSEN={(6,0),(4,11),(5,10),(7,11),(6,10),(3,0),(7,9),(9,10),(3,1),(1,0),(2,2),(6,1),(6,3),(8,11),(4,8),(6,7)}      # stones it has had out already
    for i in range(12):
        R=RT+FL(i)
        for k in range(NB):
            if (i,k) in GONE:continue
            a0=(k+.5+.5*(i%2))*tau/NB;w=tau/NB*R*.993;dpt=.17+FL(i);ro=R+rb.uniform(-.004,.008)+((i,k) in LOOSEN)*rb.uniform(.03,.085)
            def f(p):r=ro-dpt/2+p[2];a=a0+p[0]/R;return A_([np.sin(a)*r,ys[i]+CH/2+p[1],np.cos(a)*r])
            put((w,CH*.988,dpt),f'c{i}_{int(k//3)}',100+i*20+k,f,.0065)
    for k in range(8):      # battlements
        a0=(k+.5)*tau/8;R=RT+.115
        def f(p):r=R-.075+p[2];a=a0+p[0]/R;return A_([np.sin(a)*r,ys[11]+CH+.075+p[1],np.cos(a)*r])
        put((.225,.165,.17),f'c11_{int(k//2)}',500+k,f,.009)
    for i,(x,y,z,s) in enumerate(LOOSE):M=Rt.from_euler('YXZ',[rb.uniform(0,90),*(rb.uniform(-40,40,2)*(i>5))],degrees=True).as_matrix();put((s*1.15,s,s),f'loose_{i+1}',600+i,lambda p:p@M.T+[x,y,z],.010)
    # a hollow behind the gaps, black but for the light the worm has left there
    n,m=512,256;y,x=np.mgrid[0:m,0:n];e=np.zeros((m,n));Hh=ys[11];a_=(x+.5)/n*tau;yy=(1-(y+.5)/m)*Hh
    for i,k in GONE:a0=(k+.5+.5*(i%2))*tau/NB;d=(a_-a0+np.pi)%tau-np.pi;e+=np.exp(-(d*RT/.17)**2-((yy-ys[i]-CH*.42)/.14)**2)*(.30+.45*((i*7+k*5)%3)/2)
    w=Noise(9)(np.stack([np.cos(a_)*2,np.sin(a_)*2,yy*4],-1).astype(f4),1.6);e=np.clip(e*(.80+.40*w),0,1.05)[...,None];f=FG.tag+'-core';save(np.clip(e*A_([.08,.58,.13])+e**3*A_([.42,.34,.24]),0,1),f+'-e.png');save(np.zeros((m,n,3))+A_([.03,.035,.02]),f+'-c.png');FG.tex['core']=dict(c=f+'-c.png',e=f+'-e.png',rough=.95,metal=0,size=256)
    a=np.linspace(0,tau,49);R=RT-.135;P=np.vstack([np.c_[np.sin(a)*R,0*a+y,np.cos(a)*R] for y in (0,Hh)]);j=np.arange(48);FG.put('silk|core',P,np.vstack([np.c_[j,j+1,j+49],np.c_[j+1,j+50,j+49]]),np.vstack([np.c_[a/tau,0*a+1],np.c_[a/tau,0*a]]),'core',np.ones(3),np.vstack([np.c_[np.sin(a),0*a,np.cos(a)]]*2))
now('stones')
if not os.environ.get('QUICK'):settle(FG,skip=('seam','core'),floor={1:.40,2:.62,3:.46}[STAR],cast=lambda k:'seam' not in k);now('settled')
FG.out();json.dump(dict(up=UPS,order=B),open(FG.tag+'-bones.json','w'));d=dict(base=SN.base,out=SN.out,head=SN.head,look=SN.look,r=SN.r,L=SN.L,n=len(SN.names)-1,a=SN.a,b=SN.b)
if STAR==3:d.update(ys=ys)
pickle.dump(d,open(FG.tag+'-line.pkl','wb'));now('done')
