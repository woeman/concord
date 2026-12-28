# The Shamir (ancient Israel): the worm that cut the stones of the Temple. On a split stone; on the blocks it has cut; round a tower it is cutting.
# python shamir.py STAR      (QUICK=1 leaves out the soft shading; KEEP=1 keeps the carved pieces)
import bpy,sys,os,time,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from laid import *
from gear import *
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True)
N1,N2,N3=Noise(4),Noise(19),Noise(37);B=['root','hips'];UPS={'root':None,'hips':'root'};J={'root':np.zeros(3),'hips':A_([0,{1:.30,2:.40,3:.80}[STAR],0])}
def bone(n,at,up='root'):B.append(n);UPS[n]=up;J[n]=A_(at,float)
r_={1:.128,2:.158,3:.196}[STAR];HS={1:.76,2:.93,3:1.14}[STAR];KEEP=os.environ.get('KEEP')
def kept(name,make):
    f=f'/tmp/shamir-{name}.pkl'
    if KEEP and os.path.exists(f):return pickle.load(open(f,'rb'))
    q=make();pickle.dump(q,open(f,'wb'));return q
# ------------------------------------------------------------------ what it lies on
if STAR==1:      # a boulder, split clean through
    rg=np.random.default_rng(3);PL=[(n_(A_([rg.normal(),rg.normal()*.8+.15,rg.normal()])),rg.uniform(.70,.90)) for _ in range(22)]
    split=lambda p:p[...,0]*.90+p[...,2]*.38+.030*N1(p,2.6)+.012*N2(p,9.)-.03
    def rock(p):
        q=(p-A_([0,.235,-.02],f4))/A_([.62,.415,.50],f4);d=np.linalg.norm(q,axis=-1)-1
        for n,k in PL:d=np.maximum(d,q@n.astype(f4)-k)
        return (np.maximum(d*.40+.010*N1(p,5.)+.005*N2(p,13.),.004-p[...,1])).astype(f4)
    half=lambda m:(lambda p:np.maximum(rock(p),(m*-split(p)+.010+.030*np.clip(p[...,1],0,1)).astype(f4)))
    HV=kept('halves',lambda:[mesh(half(m),(-.66,-.02,-.60),(.66,.72,.56),.0105,4200) for m in (1,-1)]);tree=bvh(np.vstack([v for v,f in HV]),np.vstack([HV[0][1],HV[1][1]+len(HV[0][0])]))
    bone('half_1',[.25,.02,.05]);bone('half_2',[-.25,.02,-.05]);now('stone')
    P=curve([[1.50,0,-.50],[1.12,0,-.34],[.80,0,-.14],[.56,0,.03],[.36,0,.03],[.17,0,-.10],[-.02,0,-.13],[-.17,0,-.02],[-.19,0,.12]],160);y=[]
    for x,_,z in P:
        h=[tree.ray_cast((x+dx,2.,z+dz),(0,-1,0))[0] for dx,dz in ((0,0),(.05,0),(-.05,0),(0,.05),(0,-.05))];y.append(max([q[1] for q in h if q is not None] or [0.]))
    P[:,1]=nd.gaussian_filter1d(A_(y),7,mode='nearest')+r_*.86;SN=Laid('',P,UP,[-.14,P[-1,1]+.37,.40],(-2,8,0),r_,1.56,14,.55,.50)
if STAR==2:
    S_=.285;BL=[(x*S_*1.02,S_/2,z*S_*1.02,0) for x in (-1.5,-.5,.5,1.5) for z in (-1,0,1)]+[(-.30,S_/2,.60,24),(.33,S_/2,.62,-14),(.02,S_/2,.585,4)]+[(x*S_*1.03,S_*1.5,z*S_*1.03,(x*7+z*13)*2) for x in (-1,0,1) for z in (-.52,.52)]+[(-.02,S_*2.42,-.02,38),(.46,S_*1.62,-.05,30)]
    for i,b in enumerate(BL):bone(f'block_{i+1}',b[:3])
    bone('core',[0,.1,0]);h=S_*2+r_*.92;SN=Laid('',curve([[-1.10,r_,-.62],[-1.02,r_,-.20],[-.80,r_*1.0,.22],[-.60,.40,.36],[-.42,h*.93,.18],[-.36,h,-.12],[-.10,h,-.34],[.22,h,-.27],[.36,h,.00],[.22,h+.02,.23],[-.02,h+.08,.29]],260),UP,[.02,1.40,.36],(4,0,0),r_,2.62,17,.62,.62)
if STAR==3:
    RT,CH,NB=.43,.172,12;CUT={4:.050,8:.060};ys=[];y=0.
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
SN.J=J;SN.bones(B,UPS,J,[0,-.03*HS,.02*HS])
FG=Figure(f'sh{STAR}',B,J);SM=Smith(FG,B,1.4);stuffs(FG.tex,seed=5,tag=FG.tag+'-');SP=SN.S;L=SP.L;now(f'{len(B)} bones')
# ------------------------------------------------------------------ its skin: green glass in rings, lit from inside
RINGS=13;DEEP,GLASS,PALE=A_([.036,.275,.085]),A_([.070,.470,.120]),A_([.50,.80,.26])
def glass(file,n=768,seed=5):
    r=np.random.default_rng(seed);U,V=np.meshgrid((np.arange(n)+.5)/n,(np.arange(n)+.5)/n);g=lambda s_:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(n,n)),s_,mode='wrap'));a2,a8,a26=g(2),g(8),g(26);lo=g((20,60));fib=g((26,2.2));f=(V*RINGS+.05*lo)%1;dome=1-np.abs(2*f-1)**2.6;H=dome*(.8+.12*lo)+.05*g((3,26))+.05*a8;hh=H*7.;gx=(np.roll(hh,-1,1)-np.roll(hh,1,1))*.5;gy=(np.roll(hh,-1,0)-np.roll(hh,1,0))*.5;z=1/np.sqrt(1+gx**2+gy**2);save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),file+'-n.png')
    k=np.clip(.62*dome+.16*a26*.6+.10*a8,0,1)[...,None];c=DEEP*(1-k)+GLASS*k;e=(np.exp(-((f-.86)/.075)**2)+.5*np.exp(-((f-.12)/.05)**2))[...,None]*smooth(a8,-1.4,.7)[...,None]*.55;c=c*(1-e)+PALE*e;save(c*(1+.10*fib)[...,None],file+'-c.png')
    core=np.clip(smooth(a26*.95+.30*a8+.07*fib,-.55,1.5)*(.55+.45*dome)+.16*dome,0,1)*(.50+.50*smooth(np.abs(U-.5)*2,.10,.70));rim=e[...,0]*.55;ge=np.stack([.05*core+.30*core**3+.34*rim,.60*core+.36*core**3+.52*rim,.085*core+.16*core**3+.05*rim],-1)*{1:.80,2:.95,3:1.15}[STAR];ge=nd.gaussian_filter(ge,(2,5,0),mode='wrap')+A_([.012,.155,.030])*(.35+.65*dome)[...,None];save(np.clip(ge,0,1),file+'-e.png')
    ro=np.clip(.10+.22*(1-dome)+.03*a8,.05,.6);save(np.stack([np.ones_like(ro),ro,np.zeros_like(ro)],-1),file+'-s.png');return dict(c=file+'-c.png',n=file+'-n.png',s=file+'-s.png',e=file+'-e.png',rough=1,metal=0,size={1:512,2:704,3:704}[STAR],bumps={1:512,2:704,3:704}[STAR],shine=256,q=88)
FG.tex['glass']=glass(FG.tag+'-glass')
def thick(s):s=np.asarray(s,float);e=np.clip(s/(r_*2.2),0,1);return r_*np.sqrt(np.clip(1-(1-e)**2,0,1))**.8*np.interp(s/L,[0,.10,.30,.62,.80,.92,1.],[.62,.82,1.,1.07,1.02,.93,.88])
def body(sides,step):
    q=np.unique(np.r_[r_*np.geomspace(.01,.5,9),np.arange(r_*.6,L,step*r_),L]);R=thick(q);v=.35/RINGS+np.r_[0,np.cumsum(np.diff(q)/(tau*np.maximum((R[1:]+R[:-1])/2,r_*.6)))];P=SP.at(q);T=n_(np.stack([np.interp(q,SP.t,SP.T[:,i]) for i in range(3)],-1));D=np.stack([np.interp(q,SP.t,SP.D[:,i]) for i in range(3)],-1);D=n_(D-T*(D*T).sum(1,keepdims=True));S=np.cross(T,D);a=np.linspace(-np.pi,np.pi,sides+1);O=np.cos(a)[None,:,None]*D[:,None]+np.sin(a)[None,:,None]*S[:,None];k=1+.055*((1-np.abs(2*((v*RINGS)%1)-1)**2.4)-.6)*smooth(q/r_,.3,1.2);V=(P[:,None]+(R*k)[:,None,None]*O).reshape(-1,3);m=sides+1
    U=np.stack(np.broadcast_arrays((a/tau+.5)[None],v[:,None]),-1).reshape(-1,2);i=np.arange((len(q)-1)*m).reshape(-1,m)[:,:-1].ravel();F=np.vstack([np.c_[i,i+m,i+1],np.c_[i+1,i+m,i+m+1]]);N=normals(V,F)
    if (N*(V-np.repeat(P,m,0))).sum()<0:F=F[:,::-1];N=-N
    for j in range(len(q)):N[j*m]=N[j*m+sides]=n_(N[j*m]+N[j*m+sides])
    return V,F,U,np.repeat(q,m),N,np.repeat(v,m)
V,F,U,q,N,v=body({1:36,2:36,3:34}[STAR],{1:.10,2:.10,3:.115}[STAR]);FG.put('silk|glass',V,F,U,SN.weigh(q,B),(.86+.14*N1(V,2.5))[:,None]*np.ones(3),N);now(f'body {len(F)}')
# ------------------------------------------------------------------ its head: blunt, heavy browed, with a mouth full of light
def fold(p):q=p.copy();q[...,0]=np.abs(q[...,0]);return q
lip=lambda x,z:-.050-.035*smooth(-z,-.30,-.02)+.020*smooth(z,.24,.38)-.030*np.exp(-((x-.10)/.05)**2)*smooth(z,.10,.25)
def lump(q):
    e=lambda c,r:ell(q,c,r);d=e((0,-.004,.00),(.212,.188,.30));d=join(d,e((.070,-.015,.200),(.140,.122,.185)),.07);d=join(d,e((.120,.110,.170),(.085,.055,.095)),.045)      # cheeks, and a brow over each eye
    d=cut(d,e((.158,.055,.246),(.062,.050,.055)),.014);d=join(d,path(q,[(.095,.120,.285),(.155,.128,.262),(.205,.085,.195)],[.018,.026,.018]),.016);d=join(d,path(q,[(.110,.005,.300),(.165,.002,.268),(.200,.030,.210)],[.012,.016,.011]),.012);d=join(d,e((0,.030,.335),(.075,.045,.045)),.030);return cut(d,e((.030,.040,.385),(.014,.011,.020)),.008)
def skull(p):q=fold(p);d=lump(q);d=cut(d,(q[...,1]-lip(q[...,0],q[...,2])).astype(f4)*np.where(q[...,2]>-.02,1,0)+np.where(q[...,2]>-.02,0,9.),.012);return cut(d,ell(q,(0,-.050,.18),(.140,.060,.170)),.012)
def under(p):q=fold(p);d=join(lump(q),ell(q,(0,-.110,.17),(.165,.080,.185)),.04);d=np.maximum(d,(q[...,1]-lip(q[...,0],q[...,2])+.004).astype(f4));d=np.maximum(d,(-q[...,2]-.02).astype(f4));return cut(d,ell(q,(0,-.055,.175),(.132,.055,.160)),.012)
hv,hf,jv,jf=kept('head',lambda:(*mesh(skull,(-.32,-.30,-.32),(.32,.32,.46),.0070,5200),*mesh(under,(-.30,-.30,-.10),(.30,.04,.46),.0070,2400)));now('head carved');HJ=J['head'];R0=SN.R0;hw=lambda p:HJ+HS*np.asarray(p,float)@R0.T
def face(p,nr,wh):
    x,y,z=np.abs(p[:,0]),p[:,1],p[:,2];c_=A_([0,-.052,.17])-p;inn=((nr*c_).sum(1)>.0)&(np.linalg.norm(c_*[1.05,2.4,.85],axis=1)<.172);inn=inn*1.;ey=np.hypot(np.hypot(x-.150,(y-.055)*1.1),(z-.25)*.7);u=(z*6.2+.10*N1(p,4.))%1;dome=1-np.abs(2*u-1)**2.6;ring=smooth(-z,-.12,.02);h=.012*(dome-1)*ring+.0016*N2(p,22.)*(1-ring)-.004*np.exp(-((np.sin(ey*150))/.35)**2)*smooth(-ey,-.13,-.07)*(1-ring)*0
    k=np.clip(.55+.25*N1(p,5.)+.10*N2(p,12.)-.35*ring*(1-dome),0,1)[:,None];c=DEEP*(1-k)+GLASS*k;ed=np.clip(np.exp(-((np.abs(y-lip(x,z)))/.018)**2)*(z>.05)*.75+ring*np.exp(-((u-.86)/.08)**2)*.5+np.exp(-((ey-.072)/.012)**2)*.45,0,1)[:,None];c=c*(1-ed)+PALE*ed;c=c*(1-inn[:,None])+A_([.30,.60,.16])*inn[:,None];dk=np.exp(-(ey/.058)**4)[:,None]*.8;c=c*(1-dk)
    co=np.clip(smooth(N1(p,4.5)+.4*N2(p,10.),-.5,1.6)*(1-dk[:,0]),0,1);g=np.stack([.05*co+.25*co**3+.35*ed[:,0],.52*co+.35*co**3+.55*ed[:,0],.08*co+.12*co**3+.06*ed[:,0]],1)*{1:.60,2:.80,3:1.}[STAR];g=g+A_([.012,.150,.030])*(1-dk);g=g*(1-inn[:,None])+A_([.62,1.,.42])*(.55+.45*smooth(z,-.05,.25))[:,None]*inn[:,None];return c,h,.11+.05*N1(p,6.)+.12*ring*(1-dome),g
picture(FG,'head',[(hv,hf,'head'),(jv,jf,'jaw')],face,768,{1:384,2:640,3:640}[STAR],HS,hw,1.,'silk',R0);now('head painted')
FG.tex['eye']=dict(rough=.05,metal=0,glow=[.010,.030,.012]);FG.tex['tooth']=dict(rough=.08,metal=0,glow=[.26,.55,.18])
for m in (1,-1):
    c=hw([m*.150,.058,.232]);z=n_(A_([m*.50,.12,.86])@R0.T);b,bq=boss(.050*HS,280,1.);n=n_(b);w=n@z;xx=n_(np.cross(UP,z));yy=np.cross(z,xx);gl=(((n@xx-.22)**2+(n@yy-.40)**2)<.030)|(((n@xx+.25)**2+(n@yy+.30)**2)<.008);col=np.where((w>.86)[:,None],A_([.005,.018,.010]),np.where((w>.62)[:,None],A_([.50,.78,.16]),A_([.02,.09,.035])));col=np.where((gl&(w>0))[:,None],A_([.90,1.,.85]),col);FG.put('silk|eye',b+c,bq,None,'head',col,n)
for m in (1,-1):      # teeth like chips of glass
    for x,z,l,bn,sg in ((.035,.330,.050,'head',-1),(.085,.300,.040,'head',-1),(.122,.250,.032,'head',-1),(.060,.318,.036,'jaw',1),(.104,.275,.030,'jaw',1)):
        a=A_([m*x,lip(x,z)+(.018 if sg<0 else -.022),z]);X,F_,U_,N_=tube([hw(a),hw(a+[0,sg*l*.6,.002]),hw(a+[0,sg*l,-.002])],HS*A_([.017,.012,.002]),5);FG.put('silk|tooth',X,F_,U_,bn,A_([.72,.95,.55]),N_)
now('face')
# ------------------------------------------------------------------ the stone
STONE=(.76,.525,.340)
FG.tex['block']=stonepic(FG.tag+'-block',STONE);FG.tex['seam']=dict(rough=.3,metal=0,glow=[.10,.74,.13]);FG.tex['core']=dict(rough=.6,metal=0,glow=[.012,.150,.022]);SEAM=A_([.10,.52,.14]);rb=np.random.default_rng(12)
def put(size,W,seed,f=lambda p:p,bevel=.011,tone=None):P,F,U,N=cutblock(size,f,bevel,seed);FG.put('hide|block',P,F,U,FG.bone(W,1),(tone or rb.uniform(.80,1.10))*A_([1.,rb.uniform(.95,1.03),rb.uniform(.90,1.05)]),N)
yaw=lambda a:A_([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]])
if STAR==1:
    def grain(p,nr,wh):
        s=np.abs(split(p));gap=(1-smooth(s,.030,.075));st=(p[:,1]*7+.5*N1(p,2.)+.8*p[:,0])%1;h=.0045*N2(p,11.)+.003*N3(p,26.)+.0016*N3(p,60.)-.004*smooth(N3(p,17.),1.3,2.);cr=np.abs(N1(p+1.7,2.3)+.22*N2(p,8.)+.08*N3(p,20.));k=smooth(-cr,-.040,-.008)*smooth(N2(p,1.7),-.5,.4);h=h-.012*k;c=A_(STONE)*1.02*(1+.09*N1(p,4.)+.06*N3(p,20.)+.05*N2(p,40.))[:,None]*(1+A_([.03,0,-.05])*N2(p,3.)[:,None]);c=c*(1-.10*np.exp(-((st-.5)/.12)**2))[:,None]*(1-.55*k)[:,None];w=smooth(nr[:,1],.2,.9)[:,None]*.14;c=c*(1+w);g=smooth(-s,-.030,-.012)*(.35+.65*smooth(p[:,1],.0,.45));near=np.exp(-((s-.022)/.022)**2);c=c*(1-.5*near)[:,None];return c,h,.90-.25*gap,A_([.10,.80,.14])*(.85*g+.16*near)[:,None]
    picture(FG,'boulder',[(HV[0][0],HV[0][1],'half_1'),(HV[1][0],HV[1][1],'half_2')],grain,1024,704,1.6);now('boulder')
    for i in range(12):a=rb.uniform(-2.4,2.4);k=rb.uniform(.56,.70);s=rb.uniform(.03,.075);M=yaw(rb.uniform(0,3));put((s,s*.8,s),'root',i,lambda p:p@M.T+[np.sin(a)*k,s*.4,np.cos(a)*k*.9],.006)
if STAR==2:
    for i,(x,y,z,a) in enumerate(BL):
        M=yaw(np.radians(a+rb.uniform(-4,4)));t=[0,0]
        if i>=len(BL)-2:e=np.radians(24 if i==len(BL)-1 else 17);M=M@A_([[1,0,0],[0,np.cos(e),-np.sin(e)],[0,np.sin(e),np.cos(e)]])
        put((S_*.97,)*3,f'block_{i+1}',i,lambda p:p@M.T+[x,y,z],.013)
    for i in range(12):a=rb.uniform(0,tau);k=rb.uniform(.74,.88);s=rb.uniform(.035,.07);M=yaw(a);put((s,)*3,'root',50+i,lambda p:p@M.T+[np.sin(a)*k,s/2,np.cos(a)*k],.006)
    for z in (-.5,.5):P=A_([[-.55,.02,z*S_*1.02],[.55,.02,z*S_*1.02],[.55,S_-.012,z*S_*1.02],[-.55,S_-.012,z*S_*1.02]]);FG.tex['seam']['two']=1;FG.put('silk|seam',P,[(0,1,2),(0,2,3)],None,'core',SEAM)      # the light still in the cuts
if STAR==3:
    GONE={(1,0),(2,0),(4,7),(5,7),(5,8),(7,1),(8,10),(6,4)}      # stones it has had out already
    for i in range(12):
        R=RT+FL(i)
        for k in range(NB):
            if (i,k) in GONE:continue
            a0=(k+.5+.5*(i%2))*tau/NB;w=tau/NB*R*.985;dpt=.17+FL(i);ro=R+rb.uniform(-.008,.014)
            def f(p):r=ro-dpt/2+p[2];a=a0+p[0]/R;return A_([np.sin(a)*r,ys[i]+CH/2+p[1],np.cos(a)*r])
            put((w,CH*.975,dpt),f'c{i}_{int(k//3)}',100+i*20+k,f,.016)
    for k in range(8):      # battlements
        a0=(k+.5)*tau/8;R=RT+.115
        def f(p):r=R-.075+p[2];a=a0+p[0]/R;return A_([np.sin(a)*r,ys[11]+CH+.075+p[1],np.cos(a)*r])
        put((.225,.165,.17),f'c11_{int(k//2)}',500+k,f,.018)
    for i,(x,y,z,s) in enumerate(LOOSE):M=Rt.from_euler('YXZ',[rb.uniform(0,90),*(rb.uniform(-40,40,2)*(i>5))],degrees=True).as_matrix();put((s*1.15,s,s),f'loose_{i+1}',600+i,lambda p:p@M.T+[x,y,z],.010)
    for c,g in CUT.items():      # light standing in the two cuts right through the tower
        a=np.linspace(0,tau,37);y0,y1=ys[c]-g-.004,ys[c]+.004;R=RT-.028;P=np.vstack([np.c_[np.sin(a)*R,0*a+y,np.cos(a)*R] for y in (y0,y1)]);n=37;i=np.arange(n-1);FG.put('silk|seam',P,np.vstack([np.c_[i,i+1,i+n],np.c_[i+1,i+n+1,i+n]]),None,f'cut_{c}',SEAM,np.vstack([np.c_[np.sin(a),0*a,np.cos(a)]]*2))
    P=np.vstack([np.c_[np.sin(a)*(RT-.15),0*a+y,np.cos(a)*(RT-.15)] for y in (.02,ys[11])]);FG.put('silk|core',P,np.vstack([np.c_[i,i+1,i+n],np.c_[i+1,i+n+1,i+n]]),None,'core',SEAM*.4,np.vstack([np.c_[np.sin(a),0*a,np.cos(a)]]*2))      # and inside it, seen where a stone is missing
now('stones')
if not os.environ.get('QUICK'):settle(FG,skip=('eye','seam','core','tooth','head'),floor=.36,cast=lambda k:'seam' not in k);now('settled')
FG.out();json.dump(dict(up=UPS,order=B),open(FG.tag+'-bones.json','w'));d=dict(base=SN.base,out=SN.out,head=SN.head,look=SN.look,r=SN.r,L=SN.L,n=len(SN.names)-1,a=SN.a,b=SN.b)
if STAR==3:d.update(ys=ys)
pickle.dump(d,open(FG.tag+'-line.pkl','wb'));now('done')
