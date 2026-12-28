# The Lion of the Tombs, cut from the banded rock above a tomb door at Hegra: python lion.py STAR   (KEEP=1 keeps the carved body)
import bpy,sys,os,time,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from beast import *;from beast import _o
from gear import *
from scipy.spatial import ConvexHull
STAR=int(sys.argv[1]);T0=time.time();P=Beast();rng=np.random.default_rng(40+STAR);J=P.J;now=lambda s:print(s,round(time.time()-T0),flush=True)
for S,m in (('L',1),('R',-1)):
    if STAR>1:
        for i,p in enumerate([(.15,1.05,.04),(.42,1.42,-.06),(.60,1.74,-.28)] if STAR==2 else [(.17,1.05,.02),(.56,1.46,-.06),(.86,1.88,-.28)]):P.add(f'wing_{S}_{i+1}','chest' if i==0 else f'wing_{S}_{i}',(m*p[0],p[1],p[2]))
if STAR>2:P.add('tomb','chest',(0,1.05,.10))
FG=Figure(f'n{STAR}',P.B,P.J);SM=Smith(FG,P.B);stuffs(FG.tex,seed=5,tarnish={1:1,2:.3,3:.08}[STAR],tag=FG.tag+'-');FG.tex['stone'].update(rough={1:.95,2:.62,3:.55}[STAR],bump={1:1.2,2:.45,3:.45}[STAR])
GOLD=G_(196,134,58);FG.tex['ember']=dict(rough=.5,metal=0,glow=[.95,.36,.05]);N1,N2,N3=Noise(3),Noise(11),Noise(23)
# ------------------------------------------------------------------ the rock: sandstone laid down in bands, rose and cream and iron red, tilted a little
BANDS=np.array([[176,98,50],[206,138,70],[222,170,104],[190,108,54],[128,52,38],[166,82,44],[214,152,86],[104,44,44],[186,104,54],[212,150,84],[142,60,40],[176,98,50]])/255.
OCHRE=np.array([.80,.53,.28])      # the paler, plainer stone his mane, face and feathers are cut from
def strata(p,k=1.):
    p=np.asarray(p,float);h=p[...,1]+.10*p[...,2]+.05*p[...,0]+({1:.034}.get(STAR,.075))*N1(p,2.6)+({1:.012}.get(STAR,.026))*N2(p,8);u=(h*{1:1.55,2:2.1,3:2.1}[STAR]*k)%1*(len(BANDS)-1);i=np.floor(u).astype(int);t=smooth(u-i,.15,.85)[...,None];c=BANDS[i]*(1-t)+BANDS[i+1]*t
    fine=.5+.5*np.sin(h*230+2.*N2(p,9));seam=np.exp(-((((h*6.3+.3*N1(p,2.))%1)-.5)/.035)**2)*smooth(N3(p,3.3),-.5,.6);c=c*(1-.060*fine[...,None])*(1-.34*seam[...,None])*(1+.05*N3(p,26))[...,None]
    leg=.45*smooth(-h,-.62,-.40)[...,None];c=c*(1-leg)+np.array([.73,.47,.32])*leg
    if STAR==1:w=smooth(N1(p,3.2)+.35*N2(p,7),-.5,.9)[...,None];g=c.mean(-1,keepdims=True);c=c*(1-w*.80)+(np.array([.50,.425,.35])*(.55+.9*g))*w*.80;c=c*.92      # the crust the weather leaves
    if STAR>1:v=smooth(N3(p*[1,.7,1],3.1)+.5*N1(p,7.5),-.1,.9)[...,None];c=c*(1-.55*v)+np.array([.44,.175,.105])*(.75+.25*fine[...,None])*.55*v
    if STAR==3:c=c*np.array([.96,.84,.76])
    return np.clip(c,0,1)
def chisel(V,F,size,much,seed=0,mask=None):   # flat faces, as a chisel leaves them: each patch is pressed toward a plane of its own
    r=np.random.default_rng(seed);c=V[r.permutation(len(V))];keep=[];T=cKDTree(c);dead=np.zeros(len(c),bool)
    for i in range(len(c)):
        if not dead[i]:keep.append(i);dead[T.query_ball_point(c[i],size)]=True
    c=c[keep];i=cKDTree(c).query(V+.12*size*np.stack([N2(V,30),N3(V,30),N1(V,30)],1))[1];N=normals(V,F);n=len(c);w=np.bincount(i,minlength=n)[:,None]+1e-9;C=np.stack([np.bincount(i,V[:,k],n) for k in range(3)],1)/w;M=n_(np.stack([np.bincount(i,N[:,k],n) for k in range(3)],1)+r.normal(size=(n,3))*w*.05)
    d=((C[i]-V)*M[i]).sum(1)[:,None]*M[i];d*=np.minimum(1,size*.35/(np.linalg.norm(d,axis=1,keepdims=True)+1e-9));k=much*(1 if mask is None else mask[:,None]);return V+d*k,n_(N*(1-.80*k)+M[i]*.80*k)
def tress(n=512):   # the stone of the mane: long grooves a chisel cut down each lock, chipped here and there
    y,x=np.mgrid[0:n,0:n]/n;w=2*np.pi;r=np.random.default_rng(9);h=np.zeros((n,n))
    for i in range(16):f=int(r.integers(3,15));h+=np.sin(w*(f*x+r.integers(1,3)*.0+.16*np.sin(w*(y*r.integers(1,3)+r.random()))*(1+f*.12))+r.random()*w)/f**.35
    h=np.tanh(h*.55);b=nd.gaussian_filter(r.normal(size=(n,n)),(9,3),mode='wrap');b/=b.std();s=nd.gaussian_filter(r.normal(size=(n,n)),1.3,mode='wrap');s/=s.std();ch=smooth(b,1.1,1.7);g=h-.55*ch+.10*s;lo=smooth(-g,.10,1.1)
    save(np.clip(np.stack([1.10-.50*lo-.10*ch+.03*s,1.08-.56*lo-.10*ch+.03*s,1.04-.60*lo-.08*ch+.03*s],-1),0,1),FG.tag+'-mane-c.png');gx=(np.roll(g,-1,1)-np.roll(g,1,1))*2.6;gy=(np.roll(g,-1,0)-np.roll(g,1,0))*2.6;save(n_(np.stack([-gx,gy,np.ones_like(g)],-1))*.5+.5,FG.tag+'-mane-n.png');FG.tex['mane']=dict(c=FG.tag+'-mane-c.png',n=FG.tag+'-mane-n.png',rough={1:.95,2:.70,3:.64}[STAR],metal=0,size=512,bumps=512)
tress();MN='hide|mane'
# ------------------------------------------------------------------ body
_c=f'/tmp/lion-body.pkl'
if os.environ.get('KEEP') and os.path.exists(_c):bv,bf,hv,hf,jv,jf,tv,tf=pickle.load(open(_c,'rb'))
else:
    bv,bf=mesh(body,(-.48,-.02,-1.04),(.48,1.40,.98),.0085,20000);hv,hf=mesh(head,(-.34,.96,.42),(.34,1.62,1.20),.0055,13000);jv,jf=mesh(jaw,(-.2,.90,.6),(.2,1.22,1.16),.0055,3000);tv,tf=mesh(tail,(-.08,.25,-1.45),(.08,1.02,-.66),.007,1400);pickle.dump((bv,bf,hv,hf,jv,jf,tv,tf),open(_c,'wb'))
bw=follow(P,bv,bf);now('carved')
def wingline(p):   # the outline of a folded wing on his side: inside is negative (z back, y up)
    z,y=p[:,2],p[:,1];a=np.array([.30,.90]);b=np.array([-.54,1.00]);q=np.c_[z,y];t=np.clip((q-a)@(b-a)/((b-a)@(b-a)),0,1);l=np.linalg.norm(b-a);d=(q-a)@np.array([-(b-a)[1],(b-a)[0]])/l;top=.055*np.sin(np.pi*np.clip(t*1.15,0,1));bot=.20*np.sqrt(np.clip(1-t,0,1))*smooth(t,-.12,.22)+.015;u=(q-a)@(b-a)/l;return np.maximum(np.maximum(-d-top,d-bot),np.maximum(-u-.03,u-l)),t,d
if STAR==1:
    ws=wingline(bv)[0];wn=normals(bv,bf);wi=smooth(-ws,-.006,.006)*smooth(np.abs(bv[:,0]),.08,.12);bv=bv+wn*(.017*wi)[:,None]   # the wing stands a finger proud of his side
    legs=1-.55*smooth(-bv[:,1],-.16,-.06)*(1-.9*wi);bv,bn_=chisel(bv,bf,.052,.85*1.,1,legs);hv,hn_=chisel(hv,hf,.026,.62,2);jv,jn_=chisel(jv,jf,.024,.5,3);tv,tn_=chisel(tv,tf,.035,.7,4)
# ------------------------------------------------------------------ one picture for the whole skin of stone
def relief(p,n):   # height in metres
    h=(.0010*N3(p,60)+.0008*N2(p,120))*(1 if STAR==1 else .30)
    if STAR==1:
        h=h*1.1-.0035*smooth(N2(p,24)-.9,0,.8)
        g=np.sin((p[:,1]*.8+p[:,2]*.6+.02*N1(p,8))*520+3*N2(p,7));h+=.0006*g*smooth(N1(p,6),-.1,.5)      # the comb of the pick
    return h
def crack(p):    # how near a split in the stone: 0 on it
    a=np.abs(N1(p,4.2)+.45*N2(p,9.5)+.10*N3(p,30));b=np.abs(N2(p+3.1,5.1)+.35*N3(p,12));return np.minimum(a,b*1.25)
ec,er=eyes(P);EYE=(ec[0]-[0,1.23,.68])/HK;EYR=er/HK      # the dark line is painted by how near the skin is to the eyeball itself, so it always lies on the lids
def paint(parts,name,n=2048,Nn=None):
    V=np.vstack([v for v,f,w in parts]);o=np.r_[0,np.cumsum([len(v) for v,f,w in parts])];F=np.vstack([f+k for (v,f,w),k in zip(parts,o)]);W=np.vstack([w for v,f,w in parts]);N=normals(V,F) if Nn is None else np.vstack(Nn);m,i,uv=unwrap(V,F,n);Q,ok=spread(raster(uv,i,np.c_[V[m],N[m]],n));p=Q[...,:3].reshape(-1,3);nr=n_(Q[...,3:].reshape(-1,3));c=strata(p);h=relief(p,nr);e=np.zeros(len(p))
    hd=np.linalg.norm((p-[0,1.24,.90])/[.21,.24,.32],axis=1)
    if name=='head':      # the face: plainer ochre, a dark nose, lines round the eyes and mouth, pale lips and chin
        q=(p-[0,1.23,.68])/HK;x,y,z=np.abs(q[:,0]),q[:,1],q[:,2];k=.80*smooth(1.25-hd,0,.4);c=c*(1-k[:,None])+(OCHRE*(1+.10*N1(p,9)+.06*N3(p,30))[:,None])*{1:.80,2:1.,3:.98}[STAR]*k[:,None]
        re=np.linalg.norm(np.c_[x,y,z]-EYE,axis=1)-EYR;ey=smooth(.0125-re,0,.0055)*(z>.10);tear=np.exp(-((x-.031-.40*(y-.004))/.0048)**2)*smooth(y,.0,.02)*smooth(.062-y,0,.01)*(z>.15);pale=np.exp(-((x-.062)/.03)**2-((y-.030)/.013)**2)*(z>.1)+.9*np.exp(-((y+.060)/.022)**2)*(z>.17)*(x>.012)+.9*smooth(-y,.10,.13)*(z>.15)
        ns=smooth(np.maximum(1-np.linalg.norm(np.c_[x/.040,(y+.004)/.024,(z-.292)/.030],axis=1),1-np.linalg.norm(np.c_[x/.014,(y+.022)/.022,(z-.294)/.022],axis=1)),-.05,.10);lip=np.exp(-((y+.082)/.007)**2)*(z>.12)*(x<.085);wh=np.exp(-((((y+.034+.012*np.sin(x*60))*95)%1-.5)/.20)**2)*np.exp(-((((x+z)*85)%1-.5)/.22)**2)*(x>.022)*(x<.075)*(y<-.030)*(y>-.068)*(z>.2)
        c=c*(1+.32*np.clip(pale,0,1))[:,None];dk=np.clip(.90*ey+.75*tear+.92*ns+.70*lip+.55*wh,0,.95)[:,None];c=c*(1-dk)+np.array([.16,.070,.050])*dk;c=np.clip(c,0,1)
    if STAR==1:
        s,t,d=wingline(p);on=(np.abs(p[:,0])>.095)&(np.abs(nr[:,0])>.18);ln=np.exp(-(s/.0085)**2);row=(d+.05)/.075;fr=np.abs(((t*13+.5*np.floor(row))%1)-.5);sc=np.exp(-((((d+.05)-.075*np.floor(row)-.018-.035*(1-(2*fr)**2)))/.0060)**2)*(row<2);lo=np.exp(-((fr-.5)*(.9/13)/.0050)**2)*(row>=2)
        g=np.maximum(ln,np.maximum(sc,lo)*(s<0))*on;h-=.0110*g;h+=.004*(s<0)*on;c=c*(1-.68*g)[:,None]+np.array([.86,.66,.50])*(.06*(s<0)*on)[:,None]
    if STAR==3:
        a=crack(p);wd=.065+.06*smooth(N3(p,3.),-.4,1.2);quiet=smooth(hd,.75,1.25)*.92+.08;k=wd*quiet;e=smooth(-a,-k,-k*.25);edge=smooth(-a,-k*2.6,-k*.9)*(1-e);c=c*(1-.55*edge)[:,None];h-=.009*smooth(-a,-k*1.5,0.)
    X=Q[...,:3];nm=height_normal(h.reshape(n,n),X,{1:.8,2:.55,3:.9}[STAR]);cv=nd.gaussian_filter(h.reshape(n,n),7)-h.reshape(n,n);c=c.reshape(n,n,3)*(1-np.clip(cv*{1:30,2:95,3:95}[STAR],-.10,.32))[...,None];f=f'{FG.tag}-{name}'
    save(c,f+'-c.png');save(nm,f+'-n.png');t=dict(c=f+'-c.png',n=f+'-n.png',rough={1:.94,2:.52,3:.50}[STAR],metal=0,size=1024 if name=='body' else 640,bumps=768 if name=='body' else 512,q=88)
    if STAR==3:e=nd.gaussian_filter(e.reshape(n,n),1.2);save(np.stack([e*1.,e*(.42+.34*e),e*(.06+.22*e)],-1),f+'-e.png');t['e']=f+'-e.png'
    FG.tex[name]=t;FG.put('hide|'+name,V[m],i,uv,W[m],np.ones(3),N[m]);now('painted '+name);return
one=lambda b,v:FG.bone(b,len(v))
_k=f'/tmp/lion-skin{STAR}.pkl'
if os.environ.get('KEEP')=='2' and os.path.exists(_k):FG.p,t=pickle.load(open(_k,'rb'));FG.tex.update(t)
else:paint([(bv,bf,bw),(tv,tf,tailw(P,tv))],'body',2048,[bn_,tn_] if STAR==1 else None);paint([(hv,hf,one('head',hv)),(jv,jf,one('jaw',jv))],'head',1024,[hn_,jn_] if STAR==1 else None);pickle.dump((FG.p,{k:FG.tex[k] for k in ('body','head')}),open(_k,'wb'))
ST='hide|stone'
for c in ec:
    b,bq=boss(er,420,1.)
    z=(b/er)@n_(np.array([np.sign(c[0])*.34,.10,1.]));FG.tex['eye']=dict(rough=.12,metal=0,glow={1:[.02,.010,.002],2:[.03,.015,.003],3:[.06,.032,.006]}[STAR]);FG.put('silk|eye',b+c,bq,None,'head',np.where((z>.965)[:,None],G_(22,12,8),np.where((z>.70)[:,None],G_(255,176,44),G_(70,34,22))))
for a,b,r,n in teeth():X,F,U,N=tube(bez([a,(a+b)/2+[0,0,.004],b],6),r*np.array([1,.96,.85,.65,.38,.05]),7);FG.put(ST,X,F,U,n,G_(236,206,172)*(1 if STAR>1 else .74),N)
X,F,U,N=tube(bez([*tongue()],8),HK*np.array([.030,.032,.033,.033,.031,.027,.02,.006]),10,flat=.36,u0=np.array([1.,0,0]));FG.put(ST,X,F,U,'jaw',G_(150,70,56),N)
# ------------------------------------------------------------------ the mane: every lock carved, each lying over the next
def lock(root,nor,flow,L,w,W,seed,tree,rows=8,sides=9,thick=.50,lift=.35,fall=.35,curl=.10,shade=1.):
    r=np.random.default_rng(seed);d=n_(flow+nor*lift);p=root-nor*.012;pts=[p.copy()];nn=nor.copy();st=L/(rows-1);ph=r.uniform(0,6.28);ns=[nn]
    for s in range(rows-1):
        d=n_(d+np.array([0,-1,0])*fall/rows*1.6-nn*.10*(s>rows*.35)+nn*.16*(s>rows*.72));p=p+d*st;h=tree.find_nearest(tuple(p))
        if h[0] is not None:
            q=np.array(h[0]);m=np.array(h[1]);g=(p-q)@m;need=w*.22
            if g<need and np.linalg.norm(p-q)<.10:p=p+m*(need-g);nn=n_(nn*.5+m*.5)
        pts.append(p.copy());ns.append(nn)
    pts=np.array(pts);t=np.linspace(0,1,rows);T=n_(np.gradient(pts,axis=0));lat=n_(np.cross(T,np.array(ns)));pts=pts+lat*(curl*L*np.sin(t*5.2+ph)*t)[:,None];R=w*.5*np.where(t<.5,.74+.20*np.sin(t/.5*np.pi/2),.94*np.cos((t-.5)/.5*np.pi/2)**.62)+.0012
    X,F,U,N=tube(pts,R,sides,lambda v,a:.15*np.cos(4*a+ph)*(1-v*.4)+.07*np.cos(7*a+ph*2+v*3)-.04,thick,u0=lat[0]);tone=(strata(np.repeat(root[None],len(X),0)+.35*(X-root))*.30+OCHRE*.84*r.uniform(.82,1.18))*({1:.80}.get(STAR,1.))*shade*(.56+.44*smooth(U[:,1],0,.42))[:,None]*(1+.20*np.cos(4*U[:,0]*6.283+ph))[:,None]
    FG.put(MN,X,F,U*[2,L*3.2]+r.random(2),W if W.ndim==1 else W,tone,N)
allv=np.vstack([bv,hv]);allf=np.vstack([bf,hf+len(bv)]);tree=bvh(allv,allf);AN=normals(allv,allf);AW=np.vstack([bw,one('head',hv)])
q=(allv-[0,1.23,.68])/HK;ax=n_(np.array([0,.55,.83]));s=(allv-np.array([0,.93,.30]))@ax;isb=np.arange(len(allv))<len(bv)
neck=isb*(smooth(s,*((.10,.13) if STAR==2 else (-.035,.02))))*(allv[:,1]>.62)*smooth(allv[:,1]-.62,0,.05)*(1-smooth(np.abs(allv[:,0])-(.20-.35*np.clip(.86-allv[:,1],0,1)),0,.03)*(allv[:,1]<.84))
face=(~isb)*smooth(-q[:,2],-.100,-.075)*(q[:,1]>.105)+(~isb)*smooth(-q[:,2],-.060,-.035)*(q[:,1]>-.12);face=np.clip(face,0,1);ear=np.linalg.norm(np.abs(q)*[1,1,1]-[.120,.100,.010],axis=1)<.047;face=face*(~ear)
def mantle(mask,gap,Lr,wr,lift,fall,seed,curl=.10,rows=8,sides=8,shade=1.):
    pt,f,b=scatter(allv,allf,mask,gap,seed);r=np.random.default_rng(seed)
    o=np.argsort(-((pt-[0,.93,.30])@ax))
    for k in o:
        p=pt[k];n=n_(np.einsum('i,ij->j',b[k],AN[allf[f[k]]]));w_=np.einsum('i,ij->j',b[k],AW[allf[f[k]]]);out=p-np.array([0,1.20,.86]);out=n_(out*[1,1,.5]);fl=out*.55+np.array([0,-.35,-.75]);u=(p-[0,.93,.30])@ax;fl=fl*[1,1,1]+np.array([np.sign(p[0])*.10,-.55*smooth(-p[1],-1.12,-.8),.35*smooth(-p[1],-.95,-.7)]);fl=n_(fl-n*(fl@n)*.9);big=.75+.45*smooth(.42-abs(u-.18),0,.4)
        L=r.uniform(*Lr)*big;L=min(L,max(.085,((p-[0,.84,.20])@n_(np.array([0,.16,.98])))*1.0-.050)) if STAR==2 and p[1]>.60 else L;W_=w_.copy();lock(p,n,fl+r.normal(size=3)*.12,L,r.uniform(*wr),W_,int(r.integers(1e9)),tree,rows,sides,lift=lift,fall=fall,curl=curl,shade=shade)
    return len(pt)
if STAR==1:n=mantle(neck,.082,(.22,.32),(.095,.135),.20,.24,7,.05,7,7,.92)+mantle(face,.062,(.19,.27),(.075,.105),.45,.2,8,.05,7,7,.95)
else:
    k={2:1.,3:1.22}[STAR];n=mantle(neck,.074,((.20,.29) if STAR==2 else (.26*k,.38*k)),(.084,.122),.34*k,.30,7,.11,8,7)+mantle(face,.044,(.21*k,.31*k),(.062,.088),.50*k,.24,8,.12,8,7)
now(f'mane {n}')
# the tuft of the tail
C=curve([(0,.42,-1.18),(0,.36,-1.29),(0,.335,-1.38)],9)
for i in range(26 if STAR>1 else 16):
    a=i*2.4;u=(i%9)/8;p=C[int(u*8)];d=n_(C[8]-C[0]);e=n_(np.cross(d,[1,0,0]));n=np.array([1.,0,0])*np.cos(a)+e*np.sin(a);lock(p+n*.02,n,d+n*.30,rng.uniform(.18,.27)*(1.1-.3*u),rng.uniform(.060,.085),FG.bone('tail_5' if u>.2 else 'tail_4',1)[0],i,bvh(tv,tf),7,6,lift=.25,fall=.0,curl=.12)
# ------------------------------------------------------------------ claws
for S,m in (('L',1),('R',-1)):
    for leg,c,s_ in (('fore',(.175,.034,.455),1.34),('hind',(.165,.032,-.625),1.18)):
        for i,o in enumerate((-.051,-.018,.018,.051)):
            z=c[2]+(.062-.016*abs(i-1.5)+.045)*s_;a=np.array([m*(c[0]+o*1.05*s_),.036,z]);X,F,U,N=tube(bez([a,a+[0,.006,.026],a+[0,-.026,.040]],6),np.array([.0105,.0100,.0085,.006,.0035,.0006])*s_*(1 if STAR>1 else .8),7);mt=ST if STAR<3 else 'metal|metal';FG.put(mt,X,F,U,f'{leg}_{S}_4',GOLD if STAR>2 else G_(96,58,44),N)
# ------------------------------------------------------------------ stone still clinging, and what he wears
def block(c,size,W,seed,flat=.0,tone=1.):   # a split lump: a hull with flat faces, each face its own shade
    r=np.random.default_rng(seed);v=n_(r.normal(size=(18,3)))*np.asarray(size)*r.uniform(.82,1.,(18,1));H=ConvexHull(v);F=orient(v,H.simplices);X=v[F].reshape(-1,3)+c;f=np.arange(len(X)).reshape(-1,3);fn=n_(np.cross(X[f[:,1]]-X[f[:,0]],X[f[:,2]]-X[f[:,0]]));N=np.repeat(fn,3,0);a=np.abs(fn).argmax(1);U=np.stack([np.where(np.repeat(a,3)==0,X[:,2],X[:,0]),np.where(np.repeat(a,3)==1,X[:,2],X[:,1])],1)*5;FG.put(ST,X,f,U,W,strata(X)*tone*np.repeat(r.uniform(.84,1.08,(len(f),1)),3,0),N)
body_=Surface(bv,bf,bw)
if STAR==1:
    # the haunch, the loins and one shoulder never left the cliff
    def cliff(p):   # his own shape grown outward in beds of sandstone: every bed and every block of it stands out by its own amount
        x,y,z=p[...,0],p[...,1],p[...,2];w=.012*np.sin(9*x+4*z)+.010*np.sin(13*z-6*x);v=(y+.16*z+w)/.074;b=np.floor(v);u=v-b;h=lambda a:np.modf(np.abs(np.sin(a)*43758.5))[0]
        cz=np.floor((z+w*2)/.17+h(b*3.1)*5);cx=np.floor(x/.20+h(b*5.7)*5);r=h(b*12.99+cz*78.2+cx*37.7);bed=h(b*7.3)
        out=.034+.105*r**1.4+.040*bed-.026*(u<.16)+.17*np.clip((y-.84)/.25,0,1)*(.35+r);edge=-.47+.12*(h(b*4.1)-.5)+.10*np.clip((y-.95)/.2,0,1)+.05*(r-.5)
        low=.60+.10*(h(cz*9.7+cx*3.3)-.5);return np.maximum(np.maximum(body(p)-out,z-edge),low-y).astype('f4')
    sv,sf=mesh(cliff,(-.60,.45,-1.25),(.60,1.60,-.28),.0100,15000)
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
    lb=connected_components(coo_matrix((np.ones(len(sf)*2),(np.r_[sf[:,0],sf[:,1]],np.r_[sf[:,1],sf[:,2]])),(len(sv),)*2),False)[1];sf=sf[lb[sf[:,0]]==np.bincount(lb).argmax()]   # no crumbs left in the air
    sv,sn=chisel(sv,sf,.026,.75,8)
    sw=follow(P,sv,sf);X=sv[sf].reshape(-1,3);f=np.arange(len(X)).reshape(-1,3);N=sn[sf].reshape(-1,3);a=np.repeat(np.abs(n_(np.cross(X[f[:,1]]-X[f[:,0]],X[f[:,2]]-X[f[:,0]]))).argmax(1),3)
    U=np.stack([np.where(a==0,X[:,2],X[:,0]),np.where(a==1,X[:,2],X[:,1])],1)*4;FG.put(ST,X,f,U,sw[sf].reshape(-1,sw.shape[1]),strata(X)*(.92+.10*np.clip(N[:,1:2],-1,1))*(1+.05*N2(X,9)[:,None]),N)
    for i in range(12):a=rng.uniform(0,6.28);block(np.array([.27*np.cos(a),rng.uniform(.66,1.12),-.60+.36*np.sin(a)]),rng.uniform(.022,.040)*np.ones(3),FG.bone('hips',1)[0],950+i)
def feather(root,d,up,L,w,W,tone,step=False,rows=9,th=.011,rib=.010,bend=.10,droop=None):
    """one feather cut from stone: a ribbed blade, thick at the root, with a rounded end or an end cut in steps"""
    d=n_(d);up=n_(up-d*(up@d));lat=np.cross(up,d);ts=np.linspace(0,1,rows)
    if step:ts=np.sort(np.r_[np.linspace(0,.62,4),.70,.701,.80,.801,.90,.901,1.]);wd=np.where(ts<=.70,.72+.28*smooth(ts,0,.3),np.where(ts<=.80,.76,np.where(ts<=.90,.54,.32)))
    else:wd=(.62+.38*smooth(ts,0,.35))*np.sqrt(np.clip(1-np.clip((ts-.72)/.285,0,1)**2,.02,1))
    xs=np.array([-1,-.52,-.13,0,.13,.52,1.]);nc=len(xs);PT=[];CO=[]
    for sg in (1,-1):
        for t,g in zip(ts,wd):
            c=root+d*L*t+up*(bend*L*t*t);h=th*(1-.55*t)
            for x in xs:z=h*(1-.75*abs(x)**2)+(rib*(1-.6*t)*np.exp(-(x/.16)**2));PT.append(c+lat*x*g*w*.5+up*z*sg);CO.append((.60+.40*smooth(t,.02,.35))*(1-.20*(abs(x)>.9))*(1-.16*(abs(abs(x)-.13)<.01)))
    R=len(ts);n=R*nc;F=[]
    for i in range(R-1):
        for j in range(nc-1):a=i*nc+j;F+=[(a,a+1,a+nc),(a+1,a+nc+1,a+nc)];b=a+n;F+=[(b,b+nc,b+1),(b+1,b+nc,b+nc+1)]
        for j in (0,nc-1):a=i*nc+j;q=[(a,a+nc,a+n),(a+nc,a+nc+n,a+n)];F+=q if j==0 else [z[::-1] for z in q]
    for i in (0,R-1):
        for j in range(nc-1):a=i*nc+j;q=[(a,a+n,a+1),(a+1,a+n,a+n+1)];F+=q if i==0 else [z[::-1] for z in q]
    X=np.array(PT);F=np.array(F);fn=np.cross(X[F[:,1]]-X[F[:,0]],X[F[:,2]]-X[F[:,0]]);top=(F<n).all(1);
    if (fn[top]@up).sum()<0:F=F[:,::-1]
    U=np.c_[np.tile(np.tile(xs*w*3,R),2),np.tile(np.repeat(ts*L*3,nc),2)]+rng.random(2);C=(strata(X)*.55+OCHRE*.45)*np.array(CO)[:,None]*tone;FG.put(ST,X,F,U,W,C)
    return X
if STAR>1:
    for S,m in (('L',1),('R',-1)):
        A=[J[f'wing_{S}_{i}'] for i in (1,2,3)];tip=A[2]+(A[2]-A[1])*.55+[m*.03,.02,-.10];arm=curve([A[0]-[m*.05,.06,-.03]]+A+[tip],41);sp=n_(np.array([m*.62,.10,.78]))      # which way the wing's face looks
        wt=lambda u:(lambda W:W)(np.sum([FG.bone(f'wing_{S}_{i+1}',1)[0]*w for i,w in enumerate((1-smooth(u,.28,.46),smooth(u,.28,.46)*(1-smooth(u,.55,.74)),smooth(u,.55,.74)))],0));k={2:1.,3:1.30}[STAR];step=STAR==3
        X,F,U,N=tube(arm,np.interp(np.linspace(0,1,41),[0,.12,.45,.75,1],[.070,.062,.048,.036,.012])*k**.5,12,None,.8);ui=np.clip(np.round(U[:,1]*40).astype(int),0,40)/40;FG.put(ST,X,F,U*[2,6],np.array([wt(u) for u in ui]),strata(X)*.95,N)
        def row(n,u0,u1,L,wd,off,tone,a0,a1,stepped):
            for i in range(n):
                t=i/(n-1);u=u0+(u1-u0)*t;p=arm[int(u*40)];ang=np.radians(a0+(a1-a0)*t);d=np.array([m*(.62*np.cos(ang)+.35*np.sin(ang)),np.sin(ang),-.80*np.cos(ang)]);d=n_(d-sp*(d@sp)*.85);feather(p+sp*off,d,sp,np.interp(t,np.linspace(0,1,len(L)),L)*k*rng.uniform(.97,1.03),wd*k**.5,wt(u),tone,stepped,rows=8 if L[0]>.2 else 6,bend=-.06)
                if stepped and i<n-1:      # fire showing through the joints between the great feathers
                    l=np.interp(t,np.linspace(0,1,len(L)),L)*k;b=arm[int((u0+(u1-u0)*(i+.5)/(n-1))*40)];ag=np.radians(a0+(a1-a0)*(i+.5)/(n-1));e=np.array([m*(.62*np.cos(ag)+.35*np.sin(ag)),np.sin(ag),-.80*np.cos(ag)]);e=n_(e-sp*(e@sp)*.85);X,F,U,N=tube(bez([b+e*l*.25,b+e*l*.48,b+e*l*.72],5),np.array([.004,.0065,.007,.005,.001]),5,None,1.,u0=np.cross(e,sp));FG.put('hide|ember',X,F,U,wt(u),np.array([.9,.42,.12]),N)
        row(11,.98,.52,(.62,.72,.72,.64),.104,-.012,1.00,66,8,step);row(9,.50,.12,(.60,.54,.44,.32),.104,-.010,1.0,4,-24,step)
        row(11,.94,.42,(.38,.42,.36),.090,.012,1.08,62,2,False);row(8,.42,.10,(.34,.28,.20),.090,.013,1.08,0,-24,False);row(14,.92,.10,(.17,.18,.14),.066,.032,.94,58,-20,False);row(14,.90,.06,(.095,.10,.085),.056,.046,1.12,55,-16,False)
        # the shoulder of the wing: small scales that hide where it leaves him
        pt,f,b=scatter(bv,bf,((np.linalg.norm((bv-(A[0]-[m*.02,.06,.0]))*[1,1,.8],axis=1)<.13)&(np.sign(bv[:,0])==m))*1.,.036,6)
        for q_,ff,bb in zip(pt,f,b):n=n_(np.einsum('i,ij->j',bb,body_.N[bf[ff]]));feather(q_-n*.004,np.array([m*.1,-.25,-1.]),n,.085*k**.5,.052,np.einsum('i,ij->j',bb,bw[bf[ff]])*.75+FG.bone(f'wing_{S}_1',1)[0]*.25,1.05,False,rows=6,th=.008,rib=.005,bend=.12)
    # a collar round the root of the mane: a flat band between two cords, set with rosettes as on the temple walls
    cc=np.array([0,.84,.200]);cx=n_(np.array([0,.16,.98]));e1=np.array([1.,0,0]);e2=np.cross(cx,e1);TB=bvh(bv,bf[(bv[bf][:,:,1].min(1)>.60)]);L=[];LN=[];LW=[]
    for a in np.linspace(0,2*np.pi,73):
        d=np.cos(a)*e1+np.sin(a)*e2;h=TB.ray_cast(tuple(cc+d*.7),tuple(-d),.7);x=np.array(h[0]) if h[0] is not None else cc+d*.25;L.append((x-cc)@d);LN.append(d)
    rr=nd.gaussian_filter1d(np.array(L[:-1]),1.6,mode='wrap');rr=np.maximum(rr,np.array(L[:-1]));rr=nd.gaussian_filter1d(rr,1,mode='wrap');rr=np.r_[rr,rr[0]]+(.050 if STAR==2 else .020);LN=np.array(LN);ring=cc+LN*rr[:,None];kt=cKDTree(bv);wr=bw[kt.query(ring)[1]];wr=nd.gaussian_filter1d(wr[:-1],2,axis=0,mode='wrap');wr=np.vstack([wr,wr[:1]]);hw=.074 if STAR==2 else .062;mat,tn=(ST,OCHRE*[1.02,.90,.80]) if STAR==2 else ('metal|metal',GOLD);big=1.62 if STAR==2 else 1.
    X=np.vstack([ring+cx*(q*hw)+LN*(.016-.006*q*q) for q in (-1,-.5,0,.5,1)]);m_=len(ring);F=np.array([z for i in range(4) for j in range(m_-1) for z in ((i*m_+j,i*m_+j+1,i*m_+m_+j),(i*m_+j+1,i*m_+m_+j+1,i*m_+m_+j))]);N=normals(X,F);LL=np.tile(LN,(5,1))
    if (N*LL).sum()<0:F=F[:,::-1];N=-N
    FG.put(mat,X,F,np.c_[np.tile(np.linspace(0,9,m_),5),np.repeat(np.arange(5)*.12,m_)],np.tile(wr,(5,1)),tn*.80,N)
    for q in (-1,1):SM.bead(ring+cx*(q*hw)+LN*.012,.0095,mat,tn,wr,8,True,twist=5)
    seg=np.r_[0,np.cumsum(np.linalg.norm(np.diff(ring,axis=0),axis=1))];nr=int(seg[-1]/(.088*big*.98))
    for i in range(nr):
        j=np.argmin(np.abs(seg-(i+.25)*seg[-1]/nr));c=ring[j]+LN[j]*.016;n=LN[j];a_=n_(np.cross(cx,n));w=wr[j];SM.lathe([(0,.010*big),(.008*big,.010*big),(.012*big,.006*big),(.013*big,0)],c,n,mat,w[None],tn*1.05,12)
        for t in np.arange(8)*np.pi/4:d=np.cos(t)*a_+np.sin(t)*np.cross(n,a_);X,F,U,N=tube(bez([c+d*.008*big,c+d*.020*big+n*.010*big,c+d*.033*big+n*.001],4),big*np.array([.004,.0075,.0085,.0065,.001])[[0,1,2,4]],5,None,.6,u0=np.cross(n,d));FG.put(mat,X,F,U,w[None],tn,N)
if STAR==3:
    # ---------------------------------------------------------------- a tomb front of Hegra on his shoulders: two half stairs at the top, cornice, pilasters, and a lit door
    FG.tex['ember']=dict(rough=.5,metal=0,glow=[.95,.36,.05]);W=FG.bone('tomb',1)
    def box(c,h,tone=1.,mat=ST,bev=.006,taper=0.):
        h=np.array(h,float);V=[];
        for sx in (-1,1):
            for sy in (-1,1):
                for sz in (-1,1):
                    for ax_ in range(3):e=np.array([sx,sy,sz])*h;e[[i for i in range(3) if i!=ax_]]-=np.array([sx,sy,sz])[[i for i in range(3) if i!=ax_]]*min(bev,h.min()*.6);e[0]*=1-taper*(sy+1)/2;V.append(e)
        V=np.array(V);H=ConvexHull(V);F=orient(V,H.simplices);X=V[F].reshape(-1,3)+c;f=np.arange(len(X)).reshape(-1,3);N=np.repeat(n_(np.cross(X[f[:,1]]-X[f[:,0]],X[f[:,2]]-X[f[:,0]])),3,0);a=np.repeat(np.abs(N[::3]).argmax(1),3);U=np.stack([np.where(a==0,X[:,2],X[:,0]),np.where(a==1,X[:,2],X[:,1])],1)*4
        FG.put(mat,X,f,U,W,strata(X,1.)*tone if mat==ST else tone,N)
    z0=.10;y0=1.10;d_=.085;wd=.255
    box([0,y0+.17,z0-.02],[wd,.25,d_-.012],.88);box([0,y0+.02,z0-.02],[wd+.03,.10,d_+.05],.9)      # the wall, and the rock it grows from
    for x in (-.205,-.105,.105,.205):
        box([x,y0+.20,z0+d_-.022],[.026,.17,.020],1.1);box([x,y0+.385,z0+d_-.016],[.036,.010,.030],1.12);box([x,y0+.366,z0+d_-.018],[.030,.012,.024],1.);box([x,y0+.052,z0+d_-.016],[.033,.014,.028],1.05)
    for y,h,o,t in ((.412,.013,.018,1.05),(.442,.017,.006,.92),(.474,.013,.026,1.12),(.505,.018,.004,.95),(.540,.014,.030,1.08),(.562,.010,.044,1.15)):box([0,y0+y,z0-.01],[wd+o,h,d_-.006+o],t)
    for m in (1,-1):      # the half stairs that crown a Nabataean tomb
        for i in range(5):h=.030*(5-i);box([m*(wd+.018-.024-.047*i),y0+.572+h,z0-.01],[.0238,h,d_-.02],1.03,bev=.003)
    box([0,y0+.165,z0+d_-.030],[.052,.115,.014],np.array([.9,.42,.12]),'hide|ember');box([-.066,y0+.17,z0+d_-.016],[.013,.13,.020],1.15);box([.066,y0+.17,z0+d_-.016],[.013,.13,.020],1.15);box([0,y0+.296,z0+d_-.014],[.088,.012,.026],1.15)
    X,F=np.array([[-.09,0,0],[.09,0,0],[0,.055,0],[-.09,0,.03],[.09,0,.03],[0,.055,.03]])+[0,y0+.309,z0+d_-.022],[(0,2,1),(3,4,5),(0,1,4),(0,4,3),(1,2,5),(1,5,4),(2,0,3),(2,3,5)];F=orient(X,F);q=X[F].reshape(-1,3);FG.put(ST,q,np.arange(24).reshape(-1,3),q[:,:2]*4,W,strata(q)*1.1)
    for x in (-.155,.155):SM.lathe([(0,.024),(.008,.024),(.012,.016),(.018,.009),(.019,0)],[x,y0+.30,z0+d_-.012],[0,0,1],'metal|metal',W,GOLD,20)
    for m in (1,-1):SM.lathe([(0,.030),(.014,.036),(.030,.030),(.046,.014),(.060,.018),(.075,.028),(.082,.022),(.084,0)],[m*.0,y0+.572,z0],[0,1,0],'metal|metal',W,GOLD,20) if m>0 else None
    # broken rock heaped at its foot
    for i in range(26):a=rng.uniform(0,6.28);block(np.array([.24*np.cos(a)*rng.uniform(.7,1.1),y0-.01+rng.uniform(-.03,.03),z0-.02+.15*np.sin(a)*rng.uniform(.7,1.1)]),rng.uniform(.030,.055)*np.ones(3),W[0],700+i)
now('dressed')
def settle(n=18,far=.16):
    al=[(k,q) for k,l in FG.p.items() for q in l];tr=bvh(np.vstack([q[0] for k,q in al]),np.vstack([q[1]+o for (k,q),o in zip(al,np.r_[0,np.cumsum([len(q[0]) for k,q in al])[:-1]])]))
    for k,l in FG.p.items():
        if 'ember' in k:continue
        for i,(X,F,N,U,W,C) in enumerate(l):a=ambient(X,N,F,[tr],n,far);l[i]=(X,F,N,U,W,np.asarray(C)*(.34+.66*np.clip(a*1.25,0,1))[:,None]**np.array([.90,1.05,1.12]))
if not os.environ.get('QUICK'):settle()
FG.out();json.dump(dict(up=P.UP,order=P.B),open(FG.tag+'-bones.json','w'));now('done')
