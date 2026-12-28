# The Twins of Ain Ghazal: python twins.py STAR. Plaster on reeds, nine thousand years old. One star, a cracked child with one staring head;
# two, a pair sharing a painted body; three, five heads on one great breaking body. The outline is read straight off the painting (twins_plan.py).
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from grown import *
from clay import *
from skimage.draw import polygon as fill
from scipy.spatial import ConvexHull
STAR=int(sys.argv[1]);QUICK=bool(os.environ.get('QUICK'));tag=f'w{STAR}';rng=np.random.default_rng(900+STAR);V3=lambda *a:np.array(a,float)
N1,N2,N3=Noise(5),Noise(17),Noise(29);smf=lambda x,a,b:smooth(x,a,b)
from twins_plan import plan
A=plan(STAR);CX,GY,K=A['at'];xy=lambda q:(np.asarray(q,float)-[CX,GY])*[1/K,-1/K];at=lambda q,z=0.:np.append(xy(q),z)
# ------------------------------------------------------------------ flat maps of the painting, in metres: how deep inside the outline, the holes, the cracks
G=.002;L=xy(A['outline']);LO=np.r_[L.min(0)-.12];HI=L.max(0)+.12;NN=np.ceil((HI-LO)/G).astype(int)[::-1]
def inside(P):m=np.zeros(NN,bool);q=(P-LO)/G;r,c=fill(q[:,1],q[:,0],NN);m[r,c]=True;return nd.distance_transform_edt(m)*G-nd.distance_transform_edt(~m)*G
RES=1024 if QUICK else 2048
SM=nd.gaussian_filter(inside(L),3.);LM=[xy(q) for q in A['holes']];HM=np.min([-inside(q) for q in LM],0)
def lines(Q):
    m=np.ones(NN,bool)
    for l in Q:
        l=xy(l);r=np.random.default_rng(int(abs(l).sum()*999))
        for a,b in zip(l[:-1],l[1:]):
            n=max(2,int(np.linalg.norm(b-a)/.0008));t=np.linspace(0,1,n)[:,None];d=n_((b-a)[::-1]*[1,-1]);w=np.interp(t[:,0],np.linspace(0,1,7),np.r_[0,r.normal(size=5)*.0036,0]);q=((a+(b-a)*t+d*w[:,None])-LO)/G;i=np.clip(np.round(q).astype(int),0,NN[::-1]-1);m[i[:,1],i[:,0]]=False
    return nd.distance_transform_edt(m)*G
CM=lines(A['cracks'])
def rd(M,p):return nd.map_coordinates(M,[(p[...,1]-LO[1])/G,(p[...,0]-LO[0])/G],order=1,mode='nearest')
def jit(p,k=1.):o=np.array(p,float);o[...,0]+=.0035*k*N2(p,22)+.002*k*N3(p,60);o[...,1]+=.0035*k*N3(p,20)+.002*k*N2(p,64);return o
# ------------------------------------------------------------------ bones
J={k:at(v) for k,v in A['joints'].items()};B=[('root',None,(0,0,0)),('hips','root',J['hips'])]
for a,b in (('spine_01','hips'),('spine_02','spine_01'),('spine_03','spine_02'),('neck_01','spine_03')):B.append((a,b,J[a]+[0,0,-.01]))
HD=A['heads'];main=A['main'];order=[main]+[i for i in range(len(HD)) if i!=main];HB=['head']+[f'head_{i+2}' for i in range(len(HD)-1)]
for n,i in zip(HB,order):
    p=at(HD[i]['neck']);
    if n!='head':B.append((n.replace('head','neck'),'spine_03',p+[0,0,-.01]))
    B.append((n,'neck_01' if n=='head' else n.replace('head','neck'),p+[0,HD[i]['h']*.16,.01]))
B.append(('jaw','head',B[[b[0] for b in B].index('head')][2]+V3(0,.02,.05)))
for S in 'LR':
    sh,el,wr,tip=[J[f'{k}{S}'] for k in ('sh','el','wr','tip')];d=n_(tip-wr);m=1 if S=='L' else -1;g=V3(0,0,1.)      # the collar sits in the shoulder, so lifting an arm never shifts it and he stands exactly as painted
    B+=[(f'arm_{S}_collar','spine_03',sh-[m*.012,0,0]),(f'arm_{S}_01',f'arm_{S}_collar',sh),(f'arm_{S}_02',f'arm_{S}_01',el),(f'arm_{S}_twist',f'arm_{S}_02',el*.45+wr*.55),(f'arm_{S}_03',f'arm_{S}_02',wr)]
    for n,z in (('thumb',.045),('index',.03),('fist',-.03)):
        for k in range(3):B.append((f'{n}_{S}_{k+1}',f'arm_{S}_03' if k==0 else f'{n}_{S}_{k}',wr+d*(.05+.03*k)+g*z-V3(m*.02*k,0,0)))
    hp,kn,an=[J[f'{k}{S}'] for k in ('hip','kn','an')]
    B+=[(f'leg_{S}_01','hips',hp),(f'leg_{S}_02',f'leg_{S}_01',kn+[0,0,.012]),(f'leg_{S}_03',f'leg_{S}_02',an),(f'toe_{S}',f'leg_{S}_03',V3(an[0],.03,.12))]
if STAR==3:
    for S in 'LR':B.append((f'stump_{S}','hips',J[f'stump{S}']))
CL=[]      # clods that hang in the air round him, and the heap he stands in
if STAR==3:
    for i,(u,v,r,z) in enumerate(A['clods']):B.append((f'clod_{i+1}','root',at((u,v),z)));CL.append(r/K)
    for i in range(6):B.append((f'heap_{i+1}','root',V3([-.72,-.42,-.02,.34,.66,.05][i],0,[.02,.12,.20,.08,.0,-.28][i])))
P=Bones(B);J_=P.J;FG=Figure(tag,P.B,P.J);BI={b:i for i,b in enumerate(P.B)}
def weigh(p):
    """how the plaster follows: judged from where a point lies in the flat outline, so reeds and shell move as one"""
    p=np.asarray(p,float);W=np.zeros((len(p),len(P.B)));x,y=p[:,0],p[:,1];left=np.ones(len(p))
    for S,m in (('L',1),('R',-1)):
        a,b=[xy(q) for q in A['pit'+S]];d=n_(np.array([(a-b)[1],-(a-b)[0]]));d=d*np.sign(d[0])*m;s=(np.c_[x,np.maximum(y,a[1])]-a)@d;k=smf(a[1]-y,0,.06);w=smf(s-k*(.03 if STAR<3 else .015),-.035+.02*k,.05-.035*k)*smf(y,J_[f'fist_{S}_3'][1]-(.09 if STAR<3 else .17),J_[f'fist_{S}_3'][1]-(.05 if STAR<3 else .13));el,wr=J_[f'arm_{S}_02'],J_[f'arm_{S}_03'];f=smf(el[1]-y,-.05,.05);h=smf(wr[1]-y,-.03,.03)
        W[:,BI[f'arm_{S}_01']]+=w*(1-f);W[:,BI[f'arm_{S}_02']]+=w*f*(1-h);W[:,BI[f'arm_{S}_03']]+=w*f*h;left=left-w
    cy=xy(A['crotch'])[1];low=smf(cy-y,-.13,.02)*np.clip(left,0,1);sd=smf(x-xy(A['crotch'])[0],-.03,.03);left=np.clip(left,0,1)-low
    for S,q in (('L',sd),('R',1-sd)):
        w=low*q
        if STAR==3:o=smf(np.abs(x-xy(A['crotch'])[0]),*A['split']);W[:,BI[f'stump_{S}']]+=w*o;w=w*(1-o)
        kn,an=J_[f'leg_{S}_02'],J_[f'leg_{S}_03'];f=smf(kn[1]-y,-.06,.06);h=smf(an[1]-y,*A['ank']);W[:,BI[f'leg_{S}_01']]+=w*(1-f);W[:,BI[f'leg_{S}_02']]+=w*f*(1-h);W[:,BI[f'leg_{S}_03']]+=w*f*h
    ys=[J_[n][1] for n in ('hips','spine_01','spine_02','spine_03')];t=np.interp(y,ys,[0,1,2,3]);i=np.clip(np.floor(t).astype(int),0,2);f=smf(t-i,.15,.85)
    for k,n in enumerate(('hips','spine_01','spine_02','spine_03')):W[:,BI[n]]+=left*((i==k)*(1-f)+(i+1==k)*f)
    return W/W.sum(1,keepdims=True)
# ------------------------------------------------------------------ the body: the painted outline blown up like a cushion, thick in the chest, round in the limbs
RT,RA,RL=A['round'];DT,DB=A['deep']
def soft_regions(p):
    x,y=p[...,0],p[...,1];a=0.
    for S,m in (('L',1),('R',-1)):
        u,v=[xy(q) for q in A['pit'+S]];d=n_(np.array([(u-v)[1],-(u-v)[0]]));d=d*np.sign(d[0])*m;a=a+smf((np.stack([x,np.maximum(y,u[1])],-1)-u)@d,-.03,.07)*smf(y,J_[f'fist_{S}_3'][1]-(.09 if STAR<3 else .17),J_[f'fist_{S}_3'][1]-(.05 if STAR<3 else .13))
    l=smf(xy(A['crotch'])[1]-y,-.14,.05)*(1-a);return a,l
YS=J_['spine_03'][1];YH=J_['hips'][1]
def thick(p):      # half the depth at each place
    a,l=soft_regions(p);t=np.interp(p[...,1],[YH-.05,(YH+YS)/2,YS],[DB,DB*.97,DT]);D=t*(1-a-l)+RA*1.02*a+RL*1.04*l;R=RT*(1-a-l)+RA*a+RL*l;x,y=p[...,0],p[...,1]
    for u,v,r,h in A['swell']:q=xy((u,v));D=D+h*np.exp(-((x-q[0])**2+(y-q[1])**2)/(r/K)**2)
    return R,D
gy,gx=np.mgrid[0:NN[0],0:NN[1]]*G;GP=np.stack([gx+LO[0],gy+LO[1]],-1);RM,DM=thick(GP);SR=np.clip(SM,0,None);ZM=np.where(SM>=RM,DM,DM*np.sqrt(np.clip(1-((RM-SR)/RM)**2,0,1)))*(SM>0);CZ=Craze(np.c_[GP[(SM>0)][::7],np.zeros(((SM>0).sum()+6)//7)],A['plates'],3,.80)
def chunk(p,s,seed=0):      # broken earth: a different height for each lump
    q=p/s+.35*np.stack([N1(p,2/s*.12),N2(p,2/s*.12),N3(p,2/s*.12)],-1);i=np.floor(q);f=q-i;r=np.modf(np.abs(np.sin(i@V3(12.9,78.2,37.7)+seed)*43758.5))[0];e=np.minimum(f,1-f).min(-1);return r-.45*smf(-e,-.12,0)
def broken(p):      # how far below the jagged edge where a limb has gone; the fresh break is earth inside a plaster shell
    d=np.full(p.shape[:-1],-9.)
    for l,(u0,u1),way in A['breaks']:
        l=xy(l);x=p[...,0];on=(x>xy((u0,0))[0])&(x<xy((u1,0))[0]);o=np.argsort(l[:,0]);e=np.interp(x,l[o,0],l[o,1])+.05*(chunk(p,.055)-.4)+.018*N2(p,9)-.10*np.clip(p[...,2],-.2,.2)*0;v=(e-p[...,1])*way
        bl=xy(A['breaklim']);lim=np.interp(p[...,0],bl[:,0],bl[:,1]);v=np.where(on,v,-9.);v=np.where((way<0)&(p[...,1]>lim),-9.,v) if way<0 else np.where(p[...,1]<lim,-9.,v);d=np.maximum(d,v)
    return d
def crackdepth(p):return rd(CM,jit(p,.55))+A['crackw']*np.clip(.42+.34*N1(p,8)+.22*N2(p,27),0,.85)      # wide here, a hair there
def body(p):
    s=rd(SM,p);R=rd(RM,p);D=rd(DM,p);z=p[...,2];d=(np.hypot(np.maximum(R-s,0),np.abs(z)*R/D)-R)*np.minimum(1,D/R)
    for c,r in A['feet']:d=join(d,ell(p,V3(*c),V3(*r)),.035)
    fr=z>-.03;c=crackdepth(p);w=A['crackw'];d=d-A['puff']*(smf(c,w,.045)-.5)*fr;d=d+.022*smf(w-c,0,w)*fr
    if A['slab']:
        g,i=CZ(np.stack([p[...,0],p[...,1],0*z],-1));r=np.random.default_rng(8).random(4000)[i%4000];d=d-A['slab']*(r-.55)*smf(g,.0,.012)*fr
    q=jit(p,1.3);h=rd(HM,q);d=cut(d,np.maximum(h+.10*np.clip(rd(ZM,p)-z,0,.05),A['holez']*D-z),.003)
    if A['breaks']:d=np.maximum(d,broken(p)*.62)
    return np.maximum(d,-p[...,1])
lo=np.r_[LO+.06,-max(DT,.12)-.09];hi=np.r_[HI-.06,max(DT,.12)+A['reach']];BV,BF=carve(body,lo,hi,A['step'],A['faces'],keep='all' if STAR==3 else 'big');BN=facing(body,BV,.004);BW=weigh(BV);now(f'body {len(BF)}')
# ------------------------------------------------------------------ paint
CREAM,OCHRE,DIRT,EARTH=[np.array(c)/255. for c in A['paints']]
def plaster(p,n,k=1.):      # lime plaster rubbed on by hand: pale, uneven, stained by the ground
    q=p*[1,.45,1];s=.7*N1(q,14)+.6*N2(q,34);c=CREAM*(1+.045*s+.05*N3(p,3.))[...,None];o=smf(N1(p+4.,2.6)+.6*N2(p,8)+.25*s,.05,1.4)[...,None];c=c*(1-.62*o)+OCHRE*.62*o;g=smf(N2(p-3.,4.)+.8*N3(p,13),.35,1.7)[...,None];c=c*(1-.52*g)+DIRT*.52*g;m=smf(-np.abs(n[...,2]),-.55,-.05)[...,None];c=c*(1-.22*m)+OCHRE*V3(1,.86,.72)*.22*m      # browner where the shape turns away, as it is painted
    fine=smf(N3(p,150)+.7*N1(p,230)+.6*N2(p,8),1.8,2.7);c=c*(1-.16*fine[...,None]);b_=N2(p*[1,.16,1],75)+.6*N3(p*[.25,1,1],60);c=c*(1+.030*b_)[...,None];h=.0011*s+.0010*N3(p,30)-.0022*fine;w,i=CR(p);t=smf(N1(p+9.,2.2)+.7*N3(p,11),.35,1.1)*smf(.0012-w,0,.0010);c=c*(1-.50*t[...,None]);return c,h-.0026*t
CR=Craze(BV,.095,5,.75)
def paint(p):return A['stripes'](p,xy,K,smf,N1,N2,N3) if A['stripes'] else []
def bodylook(p,n):
    c,h=plaster(p,n);fr=smf(p[:,2],-.05,-.01)
    for m,col in paint(p):
        m=m*(1-.55*smf(N3(p,26)+.6*N1(p,55),.5,1.2));m=m[:,None]*.90;c=c*(1-m)+np.array(col)/255.*(1+.10*N2(p*[1,.5,1],40))[:,None]*m
    d=crackdepth(p);near=np.exp(-d/.010)*fr;c=c*(1-.36*near)[:,None]+DIRT*(.14*near)[:,None];w=A['crackw'];k=smf(w*.85-d,0,w*.6)*fr;c=c*(1-.78*k)[:,None]+V3(.10,.06,.035)*(.78*k)[:,None];h=h-.007*k
    if A['slab']:g,i=CZ(np.c_[p[:,:2],0*p[:,2]]);k=smf(.0035-g,0,.003)*fr*smf(N2(p,3.),.0,.8);c=c*(1-.45*k)[:,None];h=h-.003*k;r=np.random.default_rng(8).random(4000)[i%4000];c=c*(1+.10*(r-.5)*fr)[:,None]
    q=jit(p,1.3);hh=rd(HM,q);dp=rd(ZM,p)-p[:,2];i=smf(-hh,-.004,.003)*(p[:,2]>.0)*smf(dp,.004,.012);t=smf(dp,.018,.05)[:,None];e=(CREAM*.80*(1+.12*N3(p,40))[:,None])*(1-t)+EARTH*.45*(1+.25*N2(p,25))[:,None]*t;c=c*(1-i[:,None])+e*i[:,None];h=h+i*.0015*N2(p,50)
    rim=np.exp(-np.abs(hh)/.006)*(1-i)*fr*(dp<.02);c=c*(1+.10*rim)[:,None]
    if A['breaks']:
        b=broken(p);i=smf(b,-.013,-.007)[:,None];s=rd(SM,p)-0*b;core=np.minimum(np.maximum(s,0),rd(ZM,p)-np.abs(p[:,2]));t=smf(core,.014,.026)[:,None];e=CREAM*.74*(1-t)+EARTH*(.85+.30*N2(p,24)+.2*N3(p,60))[:,None]*t;c=c*(1-i)+e*i;h=h+i[:,0]*(.004*N2(p,32)+.002*N3(p,80));near=np.exp(-np.clip(-b,0,1)/.05)*smf(N1(p,9)+.4*N2(p,30),-.4,.7);c=c*(1-.40*near*(1-i[:,0]))[:,None]
    ft=smf(.10+.05*N1(p,8)-p[:,1],0,.12)*(.55 if STAR<3 else .8);c=c*(1-.45*ft)[:,None]+DIRT*(.45*ft)[:,None]
    return np.clip(c*{1:1.10,2:1.03,3:1.}[STAR],0,1),h,None
def closer(V):f=smf(V[:,2],-.10,.03);return V*(.62+.38*f)[:,None]
m,i,uv=coat(FG,'body',BV,BF,BW,BN,bodylook,RES,*A['pics'],rough=.93,cav=40,q=84,boost=closer);FG.put('hide|body',BV[m],i,uv,BW[m],np.ones(3),BN[m]);now('body painted')
# ------------------------------------------------------------------ the reeds he was built on
def cane(r,g):
    n=512;y,x=np.mgrid[:n,:n]/n;f=nd.gaussian_filter(r.normal(size=(n,n)),(26,1.2),mode='wrap');f/=f.std();b=np.abs(((y*1+.02*g(40))%1)-.5)*2;k=smf(b,.95,.99);c=np.array([.64,.43,.235])*(1+.13*f+.08*g(30))[...,None]*(1-.5*k)[...,None];return c,f*1.2+k*3
tile(tag+'-reed',FG.tex,cane,512,256,.8,.25);FG.tex['reed']=FG.tex.pop(tag+'-reed')
def reed(a,b,r,bend=0.,W=None,sides=7):
    a,b=np.asarray(a,float),np.asarray(b,float);q=rng.normal(size=3)*[1,1,.4]*bend;C=bez([a,(a+b)/2+q,b],5);T,F,U,N=tube(C,np.array([1.,1.04,.97,1.03,.96])*r,sides);FG.put('hide|reed',T,F,U*[1,np.linalg.norm(b-a)/(.16)]+rng.random(2),weigh(T) if W is None else W(T),np.ones(3)*rng.uniform(.78,1.16)*V3(1,rng.uniform(.93,1.02),rng.uniform(.80,1.)),N)
def front(q):return float(rd(ZM,q[None])[0])
for l in A['reeds']:
    (u0,v0),(u1,v1),r,dp=l;a,b=at((u0,v0)),at((u1,v1));z=min(front(a),front(b),front((a+b)/2)) if dp<9 else 0;a[2]=b[2]=max(z-dp,.03);a[2]+=rng.normal()*.004;b[2]+=rng.normal()*.004;reed(a,b,r/K,.006)
for S in ('R','L') if STAR==3 else ():      # shins gone: bare canes from the thigh down into the plaster foot
    for (u0,v0),(u1,v1),z in A['shins'+S]:reed(at((u0,v0),z),at((u1,v1),z*1.1),7.5/K,.008,lambda T,S=S:np.tile(P.one(f'leg_{S}_02'),(len(T),1)))
# ------------------------------------------------------------------ lumps of earth
if STAR==3:
    def clay_(r,g):t=g(2)*.5+g(7)+g(22)*.7;return EARTH[None,None]*(1+.16*t)[...,None],t*1.4
    tile(tag+'-earth',FG.tex,clay_,512,384,.97,.30);FG.tex['earth']=FG.tex.pop(tag+'-earth')
    def lump(c,r,W,seed,flat=.8,ton=1.):      # a clod, split along flat faces
        q=np.random.default_rng(seed);X=n_(q.normal(size=(15 if r>.03 else 10,3)))*q.uniform(.75,1.1,(15 if r>.03 else 10,1))*[1,flat,.9];h=ConvexHull(X);F=h.simplices;c0=X.mean(0);T=X[F];T=np.where((np.einsum('ij,ij->i',np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),T.mean(1)-c0)<0)[:,None,None],T[:,::-1],T);R=np.linalg.qr(q.normal(size=(3,3)))[0];R*=np.sign(np.linalg.det(R))
        if r>.035:      # each face again in four, the middles pushed about
            o=[]
            for a,b,e in T:ab,be,ea=[(u+v)/2*(1+.16*np.sin(37*(u+v).sum()+seed)) for u,v in ((a,b),(b,e),(e,a))];o+=[(a,ab,ea),(ab,b,be),(ea,be,e),(ab,be,ea)]
            T=np.array(o)
        T=T*r;V=T.reshape(-1,3);N=np.repeat(n_(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0])),3,0);N=n_(N+.35*n_(V));a=np.abs(N).argmax(1);U=np.where((a==0)[:,None],V[:,[1,2]],np.where((a==1)[:,None],V[:,[0,2]],V[:,[0,1]]))*3.2+q.random(2);V=V@R.T+c;N=N@R.T;FG.put('hide|earth',V,np.arange(len(V)).reshape(-1,3),U,W(V) if callable(W) else np.tile(W,(len(V),1)),np.ones(3)*ton*q.uniform(.80,1.25),N)
    for i,r in enumerate(CL):lump(P.J[f'clod_{i+1}'],r,P.one(f'clod_{i+1}'),i+3,.9)
    for i,(u,v,r,z) in enumerate(A['core']):lump(at((u,v+20),z),r/K*1.1,weigh,60+i,.8,.80)
    r=np.random.default_rng(4)
    for i in range(6):
        c=P.J[f'heap_{i+1}'];W=P.one(f'heap_{i+1}')
        for k in range(17):
            s=[.105,.09,.085,.075,.066,.06,.055,.05,.045,.04,.034,.032,.03,.028,.026,.024,.022][k]*r.uniform(.85,1.2)*[1.15,.85,.62,.72,1.15,.9][i];a=r.uniform(0,6.28);d=r.uniform(0,.11)+(.085-s)*2.6;lump(c+V3(np.cos(a)*d*1.7,s*.42+(.05 if k in (1,3) else 0),np.sin(a)*d*.8),s,W,200+i*20+k,.62)
exec(open(os.path.join(HERE,'twins_head.py')).read())
if not QUICK:settle(FG,n=16,far=.14,dark=.40);l=FG.p['hide|head'];l[:]=[(*q[:5],np.asarray(q[5])*{1:1.45,2:1.30,3:1.08}[STAR]) for q in l]      # faces a little lighter than the rest: they are what is looked at
print({k:sum(len(q[1]) for q in v) for k,v in FG.p.items()},sum(len(q[1]) for v in FG.p.values() for q in v));done(FG,P)
