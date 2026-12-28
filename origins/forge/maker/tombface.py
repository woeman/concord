# The Face over the Door: python tombface.py STAR. One star, a boulder with a worn face and two snakes; two, the whole face over a tomb
# door that shuffles on its own pillars; three, a full tomb front of Hegra with a stepped crown, walking on two legs of banded rock.
from grown import *
from scipy.spatial import ConvexHull
STAR=int(sys.argv[1]);QUICK=bool(os.environ.get('QUICK'));tag=f't{STAR}';rng=np.random.default_rng(640+STAR);V3=lambda *a:np.array(a,float)
N1,N2,N3=Noise(3),Noise(11),Noise(23);hash_=lambda a:np.modf(np.abs(np.sin(a)*43758.5))[0];smf=lambda x,a,b:smooth(x,a,b)
EYE={1:V3(.02,.66,.315),2:V3(0,1.72,.36),3:V3(0,2.46,.44)}[STAR];FS={1:3.6,2:3.9,3:3.9}[STAR];g_=FS/3.05 if STAR>1 else 1.      # where he looks from, and how many times life size
HC=EYE+V3(0,.10,-.26)*g_      # the middle of the rock behind his face
# ------------------------------------------------------------------ snakes: where each leaves the rock, how it bends, where its head ends
SN=[]
if STAR==1:
    SN=[dict(p=[(-.20,.17,.23),(-.33,.36,.20),(-.27,.55,.27),(-.40,.75,.18),(-.46,.95,.12),(-.34,1.13,.17),(-.19,1.12,.27),(-.08,1.04,.34)],f=(.80,-.32,.42),r=.066,t0=.42,n=4),
        dict(p=[(.10,.13,.22),(.25,.24,.25),(.40,.42,.17),(.49,.60,.13),(.52,.77,.17),(.43,.88,.27),(.33,.84,.36)],f=(-.70,-.35,.60),r=.060,t0=.42,n=4)]
else:
    A={2:[(6,.60,1.05,-1),(46,.62,.95,-1),(-48,.60,.95,1),(80,.62,1.,1),(-84,.64,1.,-1),(114,.60,.95,-1),(-116,.60,.95,1)],
       3:[(3,.60,.95,1),(34,.66,.95,1),(-33,.68,.95,-1),(60,.78,1.,1),(-62,.78,1.,-1),(83,.86,1.,-1),(-85,.88,1.,1),(104,.84,.95,1),(-106,.82,.95,-1),(126,.80,.9,-1),(-128,.80,.9,1),(148,.74,.8,1),(-149,.74,.8,-1)]}[STAR]
    for i,(a,R,s,w) in enumerate(A):
        a=np.radians(a);o=V3(np.sin(a),np.cos(a),0);q=V3(np.cos(a),-np.sin(a),0)*w;m=np.sign(o[0]) or 1;z=V3(0,0,1.);u=V3(0,1.,0);low=max(0,-o[1]);k=R/.62*g_;r=.080*s*(1. if STAR==2 else .92);q=q*g_;z=z*g_
        c=HC+V3(0,.0,.02)
        SN.append(dict(p=[c+o*.22*k,c+o*.34*k+z*.10-q*.05,c+o*.46*k+z*.17+q*.08,c+o*.56*k+z*.16+q*.07+u*.03,c+o*.61*k+z*.21-q*.03+u*.12,c+o*.64*k+z*.30-q*.08+u*.13,c+o*(.64*k+.13)+z*.36-q*.09+u*.05],f=o*.80-q/g_*.18+z/g_*.62-u*(.26-.1*low),r=r,t0=.10,n=3 if STAR==3 else 4))
for s in SN:s['C']=curve([V3(*p) for p in s['p']],{1:46,2:30,3:22}[STAR]);s['f']=n_(V3(*s['f']))
# ------------------------------------------------------------------ bones
P=Bones([('root',None,(0,0,0)),('hips','root',{1:(0,.02,0),2:(0,.0,0),3:(0,1.02,0)}[STAR])])
P.add('head','hips',{1:(0,.55,0),2:(0,1.45,-.02),3:(0,1.98,-.04)}[STAR]);J=P.J
if STAR>1:
    DY,DH,DW,DZ={2:(.09,.80,.155,.235),3:(1.02,.64,.150,.300)}[STAR]      # the door: sill, height, half its width, how far forward it stands
    for S,m in (('L',1),('R',-1)):P.add(f'door_{S}','hips',(m*DW,DY,DZ-.03))
if STAR==3:
    LEG=[(.44,1.06,.02),(.60,.62,.05),(.70,.18,.05)]
    for S,m in (('L',1),('R',-1)):
        for i,p in enumerate(LEG):P.add(f'leg_{S}_0{i+1}','hips' if i==0 else f'leg_{S}_0{i}',(m*p[0],p[1],p[2]))
for i,s in enumerate(SN):
    C=s['C'];n=s['n'];s['k']=np.linspace(s['t0'],1,n+1)
    for j in range(n+1):P.add(f'sn_{i}_{j+1}',('head' if j==0 else f'sn_{i}_{j}'),C[int(round(s['k'][j]*(len(C)-1)))])
    P.add(f'sn_{i}_jaw',f'sn_{i}_{n+1}',C[-1]+s['f']*s['r']*.7-V3(0,s['r']*.35,0))
FG=Figure(tag,P.B,P.J)
# ------------------------------------------------------------------ the rock of Hegra: laid down in beds, rose and cream and wine red
BANDS={1:[(178,118,68),(196,140,88),(164,98,56),(204,154,102),(180,116,70),(150,78,50),(192,134,84),(178,118,68)],
       2:[(172,84,48),(188,108,62),(206,162,116),(160,70,48),(116,44,36),(168,82,54),(210,170,128),(182,98,58),(128,48,38),(172,84,48)],
       3:[(166,76,46),(184,104,62),(204,158,114),(150,62,44),(106,38,34),(162,76,52),(208,166,124),(174,90,54),(116,42,36),(166,76,46)]}[STAR];BANDS=np.array(BANDS)/255.
def rock(p,k=1.):
    p=np.asarray(p,float);h=p[...,1]+.10*p[...,0]+.06*p[...,2]+.028*N1(p,1.9)+.016*N2(p,7);u=(h*{1:1.3,2:1.55,3:1.45}[STAR]*k)%1*(len(BANDS)-1);i=np.floor(u).astype(int);t=smooth(u-i,.2,.8)[...,None];c=BANDS[i]*(1-t)+BANDS[i+1]*t;mid=BANDS.mean(0);pt=smooth(N1(p*[1,1.6,1],2.1)+.5*N2(p,6.),-.7,.9)[...,None];c=c*(1-.42*pt)+(mid*[1.,.95,.88]*(1+.10*N3(p,12)[...,None]))*.42*pt;b_=np.floor(h/.155);bk=hash_(b_*12.9+np.floor((p[...,0]+.3*p[...,2])/.27+hash_(b_*5.1)*3)*7.7)[...,None];c=c*(.86+.24*bk)
    fine=.5+.5*np.sin(h*190+2.*N2(p,9));v=smooth(N3(p*[1,.7,1],3.0)+.5*N1(p,7.5),-.1,.9)[...,None];c=c*(1-.09*fine[...,None])*(1+.07*N3(p,24)+.05*N2(p,60))[...,None];c=c*(1-.42*v)+V3(.50,.235,.125)*(.75+.3*fine[...,None])*.42*v
    return np.clip(c*({1:V3(.94,.92,.90),2:V3(.90,1.0,.98),3:V3(.90,1.0,.98)}[STAR]),0,1)
def crack(p):   # metres to the nearest split
    o=[]
    for f in (lambda q:N1(q,2.6)+.42*N2(q,7.)+.13*N3(q,24),lambda q:N2(q+3.1,3.3)+.35*N3(q,9.)+.10*N1(q,30)):
        a=f(p);g=np.sqrt(sum((f(p+np.eye(3)[i]*.004)-a)**2 for i in range(3)))/.004;o.append(np.abs(a)/np.maximum(g,11.))
    return np.minimum(*o)
def grain(p):return .0012*N3(p,55)+.0009*N2(p,110)-.0030*smooth(N2(p,22)-1.0,0,.8)
# ------------------------------------------------------------------ his face, read off a man's head as a height above the rock
STERN={'nose/nose-hump-incr':.5,'nose/nose-scale-vert-incr':.5,'nose/nose-scale-depth-incr':.35,'nose/nose-scale-horiz-incr':.4,'eyebrows/eyebrows-trans-down':.85,'eyebrows/eyebrows-trans-forward':1.,'eyebrows/eyebrows-angle-down':1.,'cheek/*-cheek-bones-incr':.9,'cheek/*-cheek-inner-decr':.7,'cheek/*-cheek-volume-decr':.6,'head/head-rectangular':.6,'eyes/*-eye-eyefold-down':.5,'mouth/mouth-laugh-lines-in':.8,'mouth/mouth-angles-down':.8,'mouth/mouth-scale-horiz-incr':.3,'chin/chin-prominent-incr':.6,'chin/chin-width-incr':.6}
def readface():
    from person import Person
    from body import man
    Q=Person(man(age=.62,weight=.45,face=STERN));V=Q.S.copy();eyes=[V[np.unique([c[0] for q in Q.F[f'helper-{s}-eye'] for c in q])] for s in 'lr'];ec=(eyes[0].max(0)+eyes[0].min(0))/2;o=V3(0,ec[1],ec[2]);V=V-o;tri=lambda q:np.array([(f[0],f[i],f[i+1]) for f in q for i in range(1,len(f)-1)])
    F=np.vstack([tri([[c[0] for c in q] for q in Q.F[k]]) for k in ('body','helper-l-eye','helper-r-eye')]);X=V[F];F=F[(np.abs(X[:,:,0]).max(1)<.105)&(X[:,:,1].min(1)>-.18)&(X[:,:,1].max(1)<.2)];t=bvh(V,F);xs=np.linspace(-.095,.095,191);ys=np.linspace(-.155,.135,291);Z=np.full((291,191),-.30)
    for i,y in enumerate(ys):
        for j,x in enumerate(xs):
            q=t.ray_cast((x,y,.4),(0,0,-1.),.62)[0]
            if q is not None:Z[i,j]=q[2]
    return Z,ec[0]
Z0,EX=readface();now('face read')
Zs=nd.gaussian_filter(Z0,1.1 if STAR==1 else .5)
def fz(p,Z=Zs):q=(p-EYE)/FS;return nd.map_coordinates(Z,[(q[...,1]+.155)/.001,(q[...,0]+.095)/.001],order=1,mode='nearest')
def edge(p):q=(p-EYE)/FS;return np.maximum(np.sqrt((q[...,0]/.074)**2+((q[...,1]+.005)/np.where(q[...,1]>-.005,.092,.128))**2)-1,0)      # 0 inside the oval of his face
def facesdf(p):
    e=edge(p);z=fz(p)*FS+EYE[2]-e*.55*FS*.30;gy,gx=GR;q=(p-EYE)/FS;ij=[(q[...,1]+.155)/.001,(q[...,0]+.095)/.001];g=1/np.sqrt(1+nd.map_coordinates(gy,ij,order=1,mode='nearest')**2+nd.map_coordinates(gx,ij,order=1,mode='nearest')**2)
    return np.maximum((p[...,2]-z)*np.clip(g,.30,1),EYE[2]-.105*FS-p[...,2])
GR=np.gradient(nd.gaussian_filter(Z0,2.),.001)
def facemarks(p,n):   # what the carver cut and the weather did: colour, depth, light
    q=(p-EYE)/FS;x,y,z=np.abs(q[:,0]),q[:,1],q[:,2];on=(edge(p)<.02)*(n[:,2]>-.2)*smooth(z,-.075,-.05);w=.004*N1(q,22)
    fur=(.30+.12*(STAR>1))*np.exp(-((y-.041+.20*x+w)/.0024)**2)*smooth(.05-x,0,.01)+.35*np.exp(-((y-.054+.12*x-w)/.0022)**2)*smooth(.05-x,0,.01)+1.2*np.exp(-((x-.0075-.10*np.maximum(y-.012,0)+.3*w)/.0022)**2)*smooth(y,.006,.014)*smooth(.026-y,0,.012)*.6+.8*np.exp(-((x-.022-.34*np.maximum(-y-.030,0)+w*.5)/.0026)**2)*smooth(-y,.028,.036)*smooth(y,-.085,-.07)
    bd=smooth(-y,.060,.078)*smooth(x-.010,-.012,.010)*0+smooth(-y-.10*x,.071,.083)+np.exp(-((y+.0565)/.0050)**2)*smooth(.030-x,0,.008)*(x>.004);bd=np.clip(bd,0,1)*smooth(.066-x,0,.012);hair=np.clip(.9*N3(q*[1,.20,.7]+[0,.05*0,0],300)+.6*N2(q*[1,.25,.7],170),-1.2,1.2)
    brow=np.exp(-((y-.0205-.12*np.minimum(x,.034)+.10*np.maximum(x-.034,0)*3)/.0052)**2)*smooth(x,.008,.014)*smooth(.058-x,0,.010);ex=np.hypot(x-EX,y+.0003);iris=np.exp(-((ex-.0060)/.0011)**2);pup=smooth(.0026-ex,-.0006,.0006);ball=smooth(.0062-ex,-.0004,.0006);sock=np.exp(-(np.hypot((x-EX)/1.5,y-.002)/.0135)**4);lip=np.exp(-((y+.0705+.003*np.cos(x*90))/.0019)**2)*smooth(.027-x,0,.005)
    bd*=(.45 if STAR==1 else 1.);brow*=(.6 if STAR==1 else 1.)
    for a in (fur,bd,brow,iris,pup,ball,sock,lip):a*=on
    return dict(fur=fur,bd=bd,hair=hair*(bd+brow*.8),brow=brow,iris=iris,pup=pup,ball=ball,sock=sock,lip=lip,on=on)
def stone(p,n,glow=0.,cr=1.):
    c=rock(p);h=grain(p);a=crack(p);wd=.0055*smooth(N3(p,2.6),-.5,1.1)+.0006;k=smooth(-a,-wd,-wd*.25);f=facemarks(p,n);on=f['on'];k=k*cr*(1-(.55 if STAR==1 else .75)*on)
    if STAR==1:pit=smooth(N2(p,24)+.7*N3(p,58)-1.25,0,.5)*smooth(N1(p,3.),-.5,.7);h=h-.007*pit;c=c*(1-.20*pit)[:,None]
    c=c*(1-.46*k)[:,None];h=h-.010*k
    skin=c*.40+V3(.585,.345,.205)*(1+.10*N1(p,7)+.07*N3(p,28))[:,None]*.60;c=c*(1-.7*on[:,None])+skin*.7*on[:,None]
    s=FS/3;h=h*(1-.45*on)-.0070*s*f['fur']+(.0024*f['hair']-.002*f['bd'])*s-.0055*s*f['iris']-.009*s*f['pup']-.007*s*f['lip']+.003*s*f['brow'];d=np.clip(.40*f['fur']+f['bd']*(.56-.16*f['hair'])+f['brow']*(.42-.15*f['hair'])+.50*f['sock']*(1-f['ball'])+.55*f['iris']+.6*f['lip'],0,.82);c=c*(1-d[:,None])+V3(.16,.075,.05)*(d*.35)[:,None]
    e=None
    if glow:g=f['ball']*(1-.75*f['pup'])*(1-.5*f['iris']);c=c*(1-.6*g[:,None])+V3(.85,.45,.12)*.6*g[:,None];e=V3(1,.46,.09)*(g*glow)[:,None]
    return np.clip(c,0,1),h,e,None
# ------------------------------------------------------------------ rough rock: every bed and every block of it stands out by its own amount
def beds(p,H=.13,B=.26,out=.05,sh=0.):
    x,y,z=p[...,0],p[...,1],p[...,2];w=.012*np.sin(9*x+4*z+sh)+.010*np.sin(13*z-6*x);v=(y+.08*x+w)/H+sh;b=np.floor(v);u=v-b;cx=np.floor((x+w*2)/B+hash_(b*5.7)*5);cz=np.floor((z+w)/B+hash_(b*3.1)*5);r=hash_(b*12.99+cz*78.2+cx*37.7);return out*(.95*r**1.3+.55*hash_(b*7.3)-.55*smooth(np.minimum(u,1-u)*-1,-.13,-.02))
def hew(V,F,size,much,seed=0,mask=None):   # flat faces, as breaking leaves them
    from scipy.spatial import cKDTree
    r=np.random.default_rng(seed);c=V[r.permutation(len(V))];keep=[];T=cKDTree(c);dead=np.zeros(len(c),bool)
    for i in range(len(c)):
        if not dead[i]:keep.append(i);dead[T.query_ball_point(c[i],size)]=True
    c=c[keep];i=cKDTree(c).query(V+.14*size*np.stack([N2(V,22),N3(V,22),N1(V,22)],1))[1];N=normals(V,F);n=len(c);w=np.bincount(i,minlength=n)[:,None]+1e-9;C=np.stack([np.bincount(i,V[:,k],n) for k in range(3)],1)/w;M=n_(np.stack([np.bincount(i,N[:,k],n) for k in range(3)],1)+r.normal(size=(n,3))*w*.05);d=((C[i]-V)*M[i]).sum(1)[:,None]*M[i];d*=np.minimum(1,size*.35/(np.linalg.norm(d,axis=1,keepdims=True)+1e-9));k=much*(1 if mask is None else mask[:,None]);return V+d*k,n_(N*(1-.75*k)+M[i]*.75*k)
small=lambda f,n:save(np.asarray(__import__('PIL.Image',fromlist=['Image']).open(f))/255.,f,n)
faceon=lambda V:smooth(edge(V),.0,.12)*1.+smooth(-(V[:,2]-EYE[2])/FS,.06,.09)*(edge(V)<.12)
exec(open(os.path.join(HERE,f'tombface_{min(STAR,2)}.py')).read())
# ------------------------------------------------------------------ the snakes
def snakeskin():
    n=512;y,x=np.mgrid[0:n,0:n]/n;w=.004*rnoise(n,6,6,4);nx,ny=14,10;a=(x+w)*nx;b=(y+w)*ny*2;r=np.floor(b);best=np.full((n,n),9.);idn=np.zeros((n,n))
    for o in (-1,0,1):
        rr=r+o;off=.5*(rr%2);k=np.floor(a-off+.5);dx=np.abs(a-off-k);dy=np.abs(b-rr-.5)/1.0;d=dx*1.0+dy*.5;m=d<best;best=np.where(m,d,best);idn=np.where(m,hash_((k%nx)*7.1+(rr%(2*ny))*3.7),idn)
    e=smooth(best,.36,.50);dome=1-np.clip(best/.5,0,1)**2;f=rnoise(n,26,26,7);belly=smooth(np.abs(((x-.75+.5)%1)-.5),.17,.12);pl=np.abs(((y*ny*1.0)%1)-.5)*2;h=(.0042*dome-.0030*e)*(1-belly)+belly*(.0020-.0050*smooth(pl,.80,.98))+.0005*f
    cr=smooth(rnoise(n,3,4,12),1.1,1.5);t=(.80+.24*(idn-.5)+.06*f)*(1-.44*e*(1-belly))*(1-.35*smooth(pl,.8,.98)*belly)*(1+.12*belly);back=smooth(np.abs(((x-.25+.5)%1)-.5),.17,.04)*smooth(rnoise(n,4,5,3),-.6,.3);t=t*(1-.30*back)*(1-.25*cr);c=np.stack([t,t*(.97-.05*e),t*(.93-.10*e)],-1);save(np.clip(c,0,1),tag+'-scale-c.png');save(tile_normal(h,.36,.30),tag+'-scale-n.png');FG.tex['scale']=dict(c=tag+'-scale-c.png',n=tag+'-scale-n.png',rough=.86,metal=0,size={1:512,2:448,3:448}[STAR],bumps={1:448,2:320,3:320}[STAR],bump=1.2)
snakeskin()
def up_(p):x=np.abs(p[...,0]);m=np.stack([x,p[...,1],p[...,2]],-1);d=join(ell(m,(0,.12,.95),(1.18,.80,1.22)),ell(m,(0,.02,2.0),(.80,.56,1.05)),.35);d=join(d,ell(m,(.55,-.05,.95),(.62,.50,.80)),.2);d=join(d,cap(m,(.62,.60,1.10),(.52,.40,2.05),.24,.15),.12);d=join(d,ell(m,(.30,.10,2.75),(.34,.34,.32)),.18);d=cut(d,ell(m,(.42,.24,2.98),(.12,.09,.16)),.05);d=cut(d,p[...,1]+.26-.06*(p[...,2]-1.),.06);return cut(d,ell(m,(0,-.42,1.75),(.60,.32,1.15)),.08)
def lo_(p):x=np.abs(p[...,0]);m=np.stack([x,p[...,1],p[...,2]],-1);d=join(ell(m,(0,-.52,.90),(.88,.40,.85)),path(m,[(.25,-.62,1.0),(.40,-.90,1.9),(.10,-1.08,2.62)],[.36,.27,.20]),.18);d=join(d,ell(m,(0,-.98,1.95),(.50,.17,.75)),.12);return cut(d,ell(m,(0,-.60,2.0),(.36,.18,.70)),.08)
def template():
    a,b={1:(2600,900),2:(1150,420),3:(620,230)}[STAR];u=mesh(up_,(-1.5,-.9,-.5),(1.5,1.2,3.3),.05,a);l=mesh(lo_,(-1.2,-1.5,-.2),(1.2,.1,3.0),.05,b);EYES=[]
    V=np.vstack([u[0],l[0]]);F=np.vstack([u[1],l[1]+len(u[0])]);W=np.zeros((len(V),2));W[:len(u[0]),0]=1;W[len(u[0]):,1]=1
    def col(p,n):
        x=np.abs(p[:,0]);f=N1(p,2.2)*.5+N3(p,6)*.5;ce=np.stack([p[:,0]*3.3,p[:,1]*3.3,p[:,2]*3.0],1);i=np.floor(ce+.35*np.stack([N1(p,1.5),N2(p,1.5),N3(p,1.5)],1));d=np.full(len(p),9.);d2=d.copy()      # head plates: cells, each with a groove round it
        for ox in (-1,0,1):
            for oy in (-1,0,1):
                for oz in (-1,0,1):
                    g=i+[ox,oy,oz];s=g+.5+.38*(np.stack([hash_(g@[1.,57.,113.]+k*9.) for k in (1,2,3)],1)-.5)*2;s[:,0]=np.abs(s[:,0]) if False else s[:,0];e=np.linalg.norm(ce-s,axis=1);lt=e<d;d2=np.where(lt,d,np.minimum(d2,e));d=np.where(lt,e,d)
        gr=smooth(-(d2-d),-.13,-.01);ey=np.linalg.norm(np.c_[x-.86,p[:,1]-.30,p[:,2]-1.62]*[.6,1,1],axis=1);ball=smooth(.20-ey,-.02,.02);ring=np.exp(-((ey-.24)/.05)**2);slit=smooth(.055*np.sqrt(np.clip(1-((p[:,1]-.30)/.155)**2,0,1))-np.abs(p[:,2]-1.62),-.008,.010)*ball;ins=smooth(-n[:,1],.55,.85)*(p[:,1]>-.45)*(p[:,2]>.7)*W0[0]+smooth(n[:,1],.55,.85)*(p[:,1]<-.45)*smooth(.36-x,0,.1);t=(.86+.07*f)*(1-.24*gr*(1-ball))*(1-.62*ring)*(1-.55*ins);c=np.stack([t,t*.96,t*.92],1);g=ball*(1-slit);c=c*(1-g[:,None])+V3(1.,.62,.24)*g[:,None];c=c*(1-.8*slit[:,None]);return np.clip(c,0,1),(-.030*gr*(1-ball)+.035*ball-.05*ring+.010*f),(V3(1,.45,.08)*(g*{1:.10,2:.35,3:.75}[STAR])[:,None]),None
    W0=[1.];n=512;bake(FG,'snake',V,F,np.pad(W,((0,0),(0,len(P.B)-2))),col,n,scale=1.,rough=.84);FG.tex['snake'].update(size={1:448,2:384,3:384}[STAR],bumps={1:384,2:320,3:320}[STAR]);small(tag+'-snake-e.png',128);return FG.p.pop('hide|snake')[0]
HT=template()
def body(C,Nr,R,W,tw,sides,mat='hide|scale'):V,F,U,N=cords(C[None],Nr[None],R[None],sides);FG.put(mat,V,F,U*[1.,3.3]+[0,rng.random()],np.repeat(W,sides+1,0),tw,N)
def tint(X,k=1.):c=rock(X);return np.clip(c*.62+V3(.60,.375,.225)*.42,0,1)*{1:1.25,2:1.34,3:1.34}[STAR]*k
HM=HC-V3(0,.02,.10)
if STAR>1:
    C,M,R=SK
    for j in range(len(C)):body(C[j],M[j],R[j],P.one('head',len(C[j])),tint(np.repeat(C[j],{2:9,3:8}[STAR],0),float(rng.uniform(.74,1.02))),{2:8,3:7}[STAR])
for i,s in enumerate(SN):
    C=s['C'];t=np.linspace(0,1,len(C));T=n_(np.gradient(C,axis=0));T[-1]=s['f'];out=n_(C-HM);e=smooth(t,.55,1.)[:,None];Nr=out*(1-e)+V3(0,1.,.05)*e;Nr=n_(Nr-T*(Nr*T).sum(1,keepdims=True));R=s['r']*np.interp(t,[0,.12,.5,.86,1],[.80,1.,1.05,.84,.80]);W=np.zeros((len(C),len(P.B)));k=s['k'];B_=['head']+[f'sn_{i}_{j+1}' for j in range(s['n']+1)]
    x=np.interp(t,np.r_[k[0]-.08,k],np.arange(len(k)+1));f=np.floor(x-.5+1e-6).astype(int);q=x-.5-f
    for a in range(len(C)):
        for o,w in ((f[a],1-smooth(q[a],.1,.9)),(f[a]+1,smooth(q[a],.1,.9))):W[a,P.B.index(B_[int(np.clip(o+0,0,len(B_)-1))])]+=w
    W[-1]=0;W[-1,P.B.index(B_[-1])]=1;sd={1:16,2:12,3:9}[STAR];X=np.repeat(C,sd+1,0);ton=float(rng.uniform(.86,1.12));body(C,Nr,R,W,tint(X,ton),sd)
    z=s['f'];y=n_(Nr[-1]-z*(Nr[-1]@z));M=np.stack([np.cross(y,z),y,z],1);V,F,N,U,w,c=HT;r=s['r']*.98*(1.12 if STAR==1 else 1.2);V=np.asarray(V)@M.T*r+C[-1]-z*r*.25;w2=np.zeros((len(V),len(P.B)));lowr=np.asarray(w)[:,1]>.5;w2[~lowr,P.B.index(B_[-1])]=1;w2[lowr,P.B.index(f'sn_{i}_jaw')]=1;FG.put('hide|snake',V,F,U,w2,tint(V,ton),np.asarray(N)@M.T)
    for m in (1,-1):      # two fangs
        a=V3(m*.34,-.22,2.45);X,F2,U2,N2_=tube(bez([a,a+[0,-.22,.10],a+[0,-.46,-.02]],4),np.array([.10,.085,.05,.008]),5);FG.put('hide|scale',X@M.T*r+C[-1]-z*r*.25,F2,U2*[.05,.05]+[.72,.02],P.one(B_[-1],len(X)),V3(.95,.78,.56),N2_@M.T)
now('snakes')
for k,x in FG.tex.items():
    if 'c' in x:x.update(q=64,nq=58)      # stone hides what a smaller file loses
if not QUICK:settle(FG,skip=('ember',),far=.22,low=.34)
print({k:sum(len(q[1]) for q in v) for k,v in FG.p.items()},sum(len(q[1]) for v in FG.p.values() for q in v));done(FG,P)
